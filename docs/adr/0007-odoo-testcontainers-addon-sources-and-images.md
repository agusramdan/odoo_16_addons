# Addon Sources and Shared Images for Odoo Testcontainers

`odoo.addons_paths` provides additional local addon roots for the runner, including separate checkouts such as Odoo Enterprise. Relative paths are resolved from the repository root; absolute paths are also allowed. This configuration applies to unit, install, integration, upgrade, browser, and automated or manual acceptance modes.

The runner searches for dependencies in the repository and all configured roots. Before creating a runtime archive, it checks for addons available through standard paths in the selected Odoo image. Those dependencies remain provided by the image and are not uploaded; additional addons that are unavailable in the image are uploaded to the container at runtime. Additional addon roots are not baked into the image.

Each root must be valid, and addon names must be unique across all local sources; an invalid root or ambiguous name stops the run. Standard modules such as `base`, `mail`, and `web` are excluded from the runtime archive when the image already provides them. The 64 MiB archive limit still applies to the target and any additional dependencies that must actually be uploaded.

Each Odoo version uses one shared Dockerfile for unit and integration testing. The image installs addon requirements, pytest, and coverage. Selenium Remote also uses this shared Odoo image. Native HttpCase continues to use a separate browser Dockerfile for Chromium and websocket-client. The Dockerfile CLI option remains available to override the project image.
