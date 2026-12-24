# -*- coding: utf-8 -*-

{
    'name': "Approval",
    'summary': "Assignment Approval Task",
    'description': """
        This addons contain
        1. Approval Task
        2. Notification for  Task Approval
        3. Assignment delegation or reassignment
    """,
    'author': "Agus Muhammad Ramdan",
    'website': "https://www.agusramdan.web.id",
    'category': 'Base',
    'version': '16.0.0.0.0',
    'depends': ['base', 'base_setup', 'mail'],
    'data': [
        'security/base_groups.xml',
        'security/ir.model.access.csv',
        'security/approval_record_rules.xml',

        'data/ir_cron.xml',
        'data/ir_actions_server_approval_task.xml',
        'data/approval_template_line_data.xml',
        'data/approval_document_data.xml',
        'data/notification_template_data.xml',
        'data/ir_actions_server_notification.xml',
        'data/ir_actions_server_data.xml',
        'views/approval_demo_views.xml',

        'views/notification_template_views.xml',
        'views/notification_log_views.xml',
        'views/reminder_task_views.xml',

        'views/approval_audit_log_views.xml',
        'views/approval_task_views.xml',
        'views/approval_task_user_views.xml',
        'views/approval_task_line_views.xml',
        'views/approval_document_views.xml',
        'views/approval_responsible_views.xml',
        'views/approval_template_views.xml',
        'views/approval_template_line_views.xml',
        'views/approval_instance_views.xml',
        'views/approval_matrix_rule_views.xml',
        'views/approval_task_assignment_history_views.xml',
        'views/reminder_log_views.xml',
        'views/user_delegation_views.xml',
        'views/chatter_template_views.xml',
        'views/ir_actions_server_views.xml',
        'views/res_config_settings_views.xml',

        'views/menuitem.xml',

        'wizard/popup_approve.xml',
        'wizard/popup_reject.xml',
        'wizard/popup_reset.xml',
        'wizard/popup_sign.xml',
        'wizard/approval_task_line_assignment.xml',
        'wizard/rule_condition.xml',
        'wizard/approval_task_user_migration.xml',

        'reports/approval_demo.xml',

    ],
    'demo': [],
    'installable': True,
    'application': True,
}
