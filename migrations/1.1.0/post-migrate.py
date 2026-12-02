# -*- coding: utf-8 -*-
"""Church Theme 1.1.0: homepage cleanup on upgrade.

Runs the same preparation as a fresh install: clears leftover demo homepage
content, switches off the old theme header/footer and the replaced homepage
blocks, and imports an existing church_media catalogue.
"""

from odoo import api, SUPERUSER_ID
from odoo.addons.church_theme.hooks import post_init_hook


def migrate(cr, version):
    env = api.Environment(cr, SUPERUSER_ID, {})
    post_init_hook(env)
