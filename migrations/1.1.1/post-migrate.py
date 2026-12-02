# -*- coding: utf-8 -*-
"""Church Theme 1.1.1: robust homepage cleanup.

Re-runs the install preparation on upgrade so homepage blocks that were added
or upgraded after the theme (church_management news block, church_media block,
old theme 1.0.x header/footer) are switched off.
"""

from odoo import api, SUPERUSER_ID
from odoo.addons.church_theme.hooks import post_init_hook


def migrate(cr, version):
    env = api.Environment(cr, SUPERUSER_ID, {})
    post_init_hook(env)
