# -*- coding: utf-8 -*-

from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    church_home_hero_eyebrow = fields.Char(
        string='Welcome line above the title',
        config_parameter='church_home.hero_eyebrow',
        default='Welcome home',
    )
    church_home_hero_title = fields.Char(
        string='Hero title',
        config_parameter='church_home.hero_title',
        default='A place to belong, believe, and become.',
    )
    church_home_hero_subtitle = fields.Text(
        string='Hero subtitle',
        config_parameter='church_home.hero_subtitle',
        default='We are a family of faith gathering to worship, grow and serve '
                'together. Whoever you are, and wherever you come from, there is '
                'a seat for you here.',
    )
    church_home_tagline = fields.Char(
        string='Footer tagline',
        config_parameter='church_home.tagline',
        default='A church for every season of life.',
    )
    church_home_service_times = fields.Text(
        string='Service times',
        config_parameter='church_home.service_times',
        default='09:00 | Sunday Worship\n10:30 | Sunday School\n19:00 | Wednesday Prayer',
        help='One service per line: "TIME | Label". Used in the hero, the '
             'welcome strip and the footer.',
    )
    church_home_timezone = fields.Char(
        string='Church timezone',
        config_parameter='church_home.timezone',
        default='Asia/Jakarta',
        help='Timezone used to display agenda and news times.',
    )
    church_home_visit_url = fields.Char(
        string='Plan-a-visit link',
        config_parameter='church_home.visit_url',
        default='/contactus',
    )
    church_home_media_url = fields.Char(
        string='All-media link',
        config_parameter='church_home.media_url',
        default='/church-media',
    )
    church_home_whatsapp = fields.Char(
        string='WhatsApp number',
        config_parameter='church_home.whatsapp',
        help='International format without spaces, for example 6281234567890. '
             'When set, a WhatsApp button is shown in the top bar and in the '
             'first-visit section.',
    )
    church_home_address = fields.Char(
        string='Church address',
        config_parameter='church_home.address',
        help='Leave empty to use the address of the company.',
    )
    church_home_phone = fields.Char(
        string='Phone',
        config_parameter='church_home.phone',
        help='Leave empty to use the phone of the company.',
    )
    church_home_email = fields.Char(
        string='Email',
        config_parameter='church_home.email',
        help='Leave empty to use the email of the company.',
    )
    church_home_map_url = fields.Char(
        string='Map link',
        config_parameter='church_home.map_url',
        help='Leave empty to build a Google Maps search from the address.',
    )

    def church_theme_cleanup_homepage(self):
        """Re-run the homepage cleanup (old blocks from other modules)."""
        from ..hooks import post_init_hook
        post_init_hook(self.env)
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Homepage cleaned',
                'message': 'Old homepage blocks have been switched off. '
                           'Reload the website to see the result.',
                'type': 'success',
                'sticky': False,
            },
        }

    def church_theme_remove_demo_content(self):
        """Delete the demo announcements/media/agenda shipped with the theme.

        Only records whose XML ID belongs to ``church_theme`` are touched, so
        real church content is never removed.
        """
        models = ('church.announcement', 'church.homepage.media', 'church.activity')
        data = self.env['ir.model.data'].sudo().search([
            ('module', '=', 'church_theme'),
            ('model', 'in', models),
        ])
        by_model = {}
        for binding in data:
            by_model.setdefault(binding.model, []).append(binding.res_id)
        removed = 0
        for model, ids in by_model.items():
            records = self.env[model].sudo().browse(ids).exists()
            removed += len(records)
            records.unlink()
        data.unlink()
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Demo content removed',
                'message': '%s demo record(s) deleted. Reload the website.' % removed,
                'type': 'success',
                'sticky': False,
            },
        }
