def get_runtime_recipients(task, approval_template, prepare_dict):
    """Return recipients from the active workflow configuration only."""
    if approval_template:
        return approval_template.get_users(**prepare_dict)
    return task.env['res.users'].browse()
