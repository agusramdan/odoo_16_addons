const requiredEnv = (name) => {
  const value = process.env[name];
  if (!value) throw new Error(`Missing required environment variable: ${name}`);
  return value;
};

const baseUrl = requiredEnv('ODOO_URL').replace(/\/+$/, '');
const database = requiredEnv('ODOO_DATABASE');
const marker = requiredEnv('ACCEPTANCE_MARKER');
const actorCredentials = JSON.parse(requiredEnv('ODOO_ACTOR_CREDENTIALS_JSON'));
const delegatePassword = actorCredentials.acceptance_delegate_b;
if (typeof delegatePassword !== 'string' || !delegatePassword) throw new Error('Missing password for the declared UI actor');
let requestId = 0;
let sessionCookie = '';

async function rpc(path, params) {
  const response = await fetch(`${baseUrl}${path}`, {
    method: 'POST',
    headers: {
      'content-type': 'application/json',
      ...(sessionCookie ? { cookie: sessionCookie } : {}),
    },
    body: JSON.stringify({ jsonrpc: '2.0', method: 'call', params, id: ++requestId }),
  });
  const cookies = response.headers.getSetCookie?.() ?? [];
  const session = cookies.map((cookie) => cookie.match(/(?:^|;\s*)session_id=([^;]+)/)?.[1]).find(Boolean);
  if (session) sessionCookie = `session_id=${session}`;

  const payload = await response.json();
  if (!response.ok || payload.error) {
    const message = payload.error?.data?.message || payload.error?.message || 'Odoo RPC request failed';
    throw new Error(message);
  }
  return payload.result;
}

async function callKw(model, method, args = [], kwargs = {}) {
  return rpc(`/web/dataset/call_kw/${model}/${method}`, { model, method, args, kwargs });
}

async function firstId(model, domain) {
  const rows = await callKw(model, 'search_read', [domain], { fields: ['res_id'], limit: 1 });
  if (rows.length !== 1) throw new Error(`Required Odoo reference was not found: ${model}`);
  return rows[0].res_id;
}

async function firstRecordId(model, domain) {
  const rows = await callKw(model, 'search_read', [domain], { fields: ['id'], limit: 1 });
  if (rows.length !== 1) throw new Error(`Required Odoo record was not found: ${model}`);
  return rows[0].id;
}

const authentication = await rpc('/web/session/authenticate', {
  db: database,
  login: 'admin',
  password: 'admin',
});
const uid = authentication?.uid;
if (!uid) throw new Error('Could not authenticate the temporary Odoo administrator');

const internalGroupId = await firstId('ir.model.data', [
  ['module', '=', 'base'], ['name', '=', 'group_user'],
]);
const featureGroupId = await firstId('ir.model.data', [
  ['module', '=', 'amr_approval'], ['name', '=', 'group_approval_task_user'],
]);
const waitingActionId = await firstId('ir.model.data', [
  ['module', '=', 'amr_approval'], ['name', '=', 'current_user_waiting_approval_task_user_action'],
]);
const instanceModelId = await firstRecordId('ir.model', [['model', '=', 'approval.instance']]);
const taskLineModelId = await firstRecordId('ir.model', [['model', '=', 'approval.task.line']]);
const admin = (await callKw('res.users', 'read', [[uid]], { fields: ['company_id'] }))[0];
const companyId = admin.company_id[0];

const today = new Date().toISOString().slice(0, 10);
const [delegatorId, delegateId] = await callKw('res.users', 'create', [[
  {
    name: 'Acceptance Delegator A',
    login: `acceptance_delegator_a_${marker.slice(-8).toLowerCase()}`,
    groups_id: [[6, 0, [internalGroupId, featureGroupId]]],
  },
  {
    name: 'Acceptance Delegate B',
    login: 'acceptance_delegate_b',
    password: delegatePassword,
    groups_id: [[6, 0, [internalGroupId, featureGroupId]]],
  },
]], { context: { no_reset_password: true } });
const delegator = (await callKw('res.users', 'read', [[delegatorId]], { fields: ['partner_id'] }))[0];

const delegationId = await callKw('user.delegation', 'create', [{
  name: `Acceptance delegation ${marker}`,
  delegator_id: delegatorId,
  delegatee_id: delegateId,
  company_id: companyId,
  start_date: today,
  end_date: today,
  state: 'active',
}]);

await callKw('approval.template', 'create', [{
  model_id: instanceModelId,
  approval_task_line_model_id: taskLineModelId,
  state_field: 'transaction_status',
  state_waiting_approvals: 'waiting',
  state_approved: 'approved',
  state_rejected: 'rejected',
}]);
const documentId = await callKw('approval.instance', 'create', [{
  name: `Acceptance document ${marker}`,
  transaction_status: 'waiting',
  transaction_model_name: 'res.partner',
  transaction_id: delegator.partner_id[0],
}]);
const instanceId = await callKw('approval.instance', 'create', [{
  transaction_model_name: 'approval.instance',
  transaction_id: documentId,
  requester_id: delegatorId,
}]);
const taskId = await callKw('approval.task', 'create', [{
  name: `Acceptance approval ${marker}`,
  user_ids: [[6, 0, [delegatorId]]],
  approval_model: 'approval.task.line',
  transaction_model_name: 'approval.instance',
  transaction_id: documentId,
  approval_instance_id: instanceId,
  company_id: companyId,
  source_remote: true,
  url: `${baseUrl}/web?db=${encodeURIComponent(database)}#id=${instanceId}&model=approval.instance&view_type=form`,
}]);
await callKw('approval.instance', 'write', [[instanceId], { approval_task_id: taskId }]);
const lineId = await callKw('approval.task.line', 'create', [{
  name: `Acceptance approval line ${marker}`,
  approval_instance_id: instanceId,
  approval_task_id: taskId,
  transaction_model_name: 'approval.instance',
  transaction_id: documentId,
  user_ids: [[6, 0, [delegatorId]]],
  type_approval: 'multi_user',
  status_approval: 'waiting_approval',
}], { context: { __skip_auto_register_approval_task_line_status: true } });
await callKw('approval.task', 'write', [[taskId], { approval_res_id: lineId }]);
await callKw('approval.task', 'action_sync_recipient_assignments', [[taskId]]);

const delegatedAssignments = await callKw('approval.task.user', 'search_read', [[
  ['task_id', '=', taskId], ['user_id', '=', delegateId],
  ['user_type', '=', 'delegate'], ['active', '=', true],
]], { fields: ['id'], limit: 2 });
if (delegatedAssignments.length !== 1) {
  throw new Error('Expected exactly one active delegated assignment for user B');
}

console.log(`ACCEPTANCE_METADATA=${JSON.stringify({
  delegate_user_id: delegateId,
  delegator_user_id: delegatorId,
  delegation_id: delegationId,
  approval_instance_id: instanceId,
  task_id: taskId,
  approval_task_line_id: lineId,
  delegated_assignment_id: delegatedAssignments[0].id,
  waiting_action_id: waitingActionId,
})}`);
