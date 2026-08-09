# -*- coding: utf-8 -*-
"""Church Theme migration: run on upgrade to 1.0.1.

Clears leftover Odoo default demo content from the website homepage(s), the
same as the post_init_hook (covers the case where the theme is upgraded rather
than freshly installed).
"""

from odoo import api, SUPERUSER_ID
from odoo.addons.church_theme.hooks import post_init_hook


def migrate(cr, version):
    env = api.Environment(cr, SUPERUSER_ID, {})
    post_init_hook(env)
