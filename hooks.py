# -*- coding: utf-8 -*-
"""Church Theme hooks."""

import json

# Minimal empty homepage template. It keeps the <div id="wrap"> node so the
# theme's homepage sections (s_hero, s_features, s_events, s_cta) still inject
# their content via inherited views, while removing any leftover Odoo default
# demo homepage content.
EMPTY_HOMEPAGE = (
    '<t name="Home" t-name="website.homepage">'
    '\n        <t t-call="website.layout">'
    '\n            <t t-set="pageName" t-value="\'homepage\'"/>'
    '\n            <div id="wrap" class="oe_structure oe_empty"/>'
    '\n        </t>'
    '\n    </t>'
)


def _reset_homepage(env):
    """Reset the arch of EVERY website.homepage view to the empty template.

    Writes the stored `arch_db` (translated JSONB) for ALL languages including
    en_US, via raw SQL so Odoo's view XML validation is bypassed (validation
    fails with "Start tag expected" when a language key is left empty). The
    <div id="wrap"> is kept so the theme's inherited sections still render.
    """
    views = env['ir.ui.view'].search([('key', '=', 'website.homepage')])
    if not views:
        return
    langs = env['res.lang'].search([('active', '=', True)]).mapped('code') or []
    if 'en_US' not in langs:
        langs = ['en_US'] + langs
    arch_map = {lang: EMPTY_HOMEPAGE for lang in langs}
    arch_json = json.dumps(arch_map)
    for v in views:
        env.cr.execute(
            "UPDATE ir_ui_view SET arch_db = %s::jsonb WHERE id = %s",
            (arch_json, v.id),
        )
    env['ir.ui.view'].clear_caches()


def post_init_hook(env):
    """Clear leftover default Odoo demo content from the website homepage(s).

    Runs automatically when this theme is installed. Idempotent and safe.
    """
    _reset_homepage(env)
