def pre_init_hook(cr):
    """Transfer existing demo configuration XML IDs to this addon."""
    cr.execute("""
        UPDATE ir_model_data
           SET module = 'amr_approval_demo'
         WHERE module = 'amr_approval'
           AND (name, model) IN (
               ('approval_demo_template', 'approval.template'),
               ('approval_demo_document', 'approval.document')
           )
    """)


def uninstall_hook(cr, registry):
    """Remove the generated demo form view before its source config is deleted."""
    from odoo import SUPERUSER_ID, api

    env = api.Environment(cr, SUPERUSER_ID, {})
    document = env.ref(
        'amr_approval_demo.approval_demo_document', raise_if_not_found=False,
    )
    if document:
        document.remove_generated_view()
