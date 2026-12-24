# -*- coding: utf-8 -*-
{
    'name': 'Approval Demo',
    'summary': 'Approval workflow configuration for demo documents',
    'version': '16.0.1.0.0',
    'category': 'Productivity/Approvals',
    'license': 'LGPL-3',
    'depends': ['base', 'mail', 'web', 'amr_approval'],
    'pre_init_hook': 'pre_init_hook',
    'uninstall_hook': 'uninstall_hook',
    'data': [
        'data/approval_demo_template_data.xml',
    ],
    'installable': True,
    'auto_install': False,
    'application': False,
}
