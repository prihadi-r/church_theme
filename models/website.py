# -*- coding: utf-8 -*-

from odoo import fields, models

from ..utils import json_ld


DEFAULT_SERVICES = (
    '09:00 | Sunday Worship\n'
    '10:30 | Sunday School\n'
    '19:00 | Wednesday Prayer'
)

SOCIAL_PLATFORMS = (
    ('facebook', 'Facebook', 'fa-facebook', 'https://www.facebook.com/'),
    ('instagram', 'Instagram', 'fa-instagram', 'https://www.instagram.com/'),
    ('youtube', 'YouTube', 'fa-youtube-play', 'https://www.youtube.com/@'),
    ('twitter', 'X', 'fa-twitter', 'https://x.com/'),
    ('linkedin', 'LinkedIn', 'fa-linkedin', 'https://www.linkedin.com/company/'),
)


class Website(models.Model):
    """Homepage data source: copy, links, agenda, news and media."""

    _inherit = 'website'

    # ------------------------------------------------------------------
    # Configuration
    # ------------------------------------------------------------------
    def _church_params(self):
        """All church_home.* parameters in a single query."""
        params = self.env['ir.config_parameter'].sudo().search(
            [('key', '=like', 'church_home.%')])
        return {param.key: param.value for param in params}

    def _church_services(self, params=None):
        params = self._church_params() if params is None else params
        raw = params.get('church_home.service_times') or DEFAULT_SERVICES
        services = []
        for line in (raw or '').splitlines():
            line = line.strip()
            if not line:
                continue
            parts = [part.strip() for part in line.split('|', 1)]
            services.append({
                'time': parts[0],
                'label': parts[1] if len(parts) > 1 else '',
            })
        return services

    def _church_contact(self, params=None):
        params = self._church_params() if params is None else params

        def param(key, default=''):
            return params.get('church_home.%s' % key) or default

        company = self.company_id.sudo()
        partner = company.partner_id
        address = param('address', (partner.contact_address or '').strip())
        phone = param('phone', company.phone or partner.phone or '')
        email = param('email', company.email or partner.email or '')
        map_url = param('map_url')
        if not map_url and address:
            from urllib.parse import quote_plus
            map_url = ('https://www.google.com/maps/search/?api=1&query='
                       + quote_plus(address.replace('\n', ', ')))
        return {
            'address': address,
            'phone': phone,
            'email': email,
            'map_url': map_url,
            'phone_href': 'tel:%s' % phone.replace(' ', '') if phone else '',
        }

    def _church_socials(self):
        socials = []
        for key, label, icon, base in SOCIAL_PLATFORMS:
            value = getattr(self, 'social_%s' % key, '')
            if not value:
                continue
            url = value if value.startswith(('http://', 'https://')) else base + value.lstrip('@')
            socials.append({'key': key, 'label': label, 'icon': icon, 'url': url})
        return socials

    def _church_home_config(self):
        params = self._church_params()

        def param(key, default=''):
            return params.get('church_home.%s' % key) or default

        whatsapp = param('whatsapp').strip()
        whatsapp_digits = ''.join(char for char in whatsapp if char.isdigit())
        return {
            'church_name': self.name,
            'eyebrow': param('hero_eyebrow', 'Welcome home'),
            'title': param(
                'hero_title',
                'A place to belong, believe, and become.'),
            'subtitle': param(
                'hero_subtitle',
                'We are a family of faith gathering to worship, grow and serve '
                'together. Whoever you are, and wherever you come from, there is '
                'a seat for you here.'),
            'tagline': param('tagline', 'A church for every season of life.'),
            'services': self._church_services(params),
            'visit_url': param('visit_url', '/contactus'),
            'watch_url': '#ch-watch',
            'prayer_url': param('prayer_url', '/church-pray'),
            'calendar_url': param('calendar_url', '/church-calendar'),
            'news_url': param('news_url', '/christianity-news'),
            'church_news_url': param('church_news_url', '/church-news'),
            'media_url': param('media_url', '/church-media'),
            'about_url': param('about_url', '/about'),
            'contact_url': '/contactus',
            'privacy_url': '/privacy',
            'whatsapp_url': 'https://wa.me/%s' % whatsapp_digits if whatsapp_digits else '',
            'year': fields.Date.context_today(self).year,
            'timezone': param('timezone', 'Asia/Jakarta'),
            'socials': self._church_socials(),
            'contact': self._church_contact(params),
        }

    # ------------------------------------------------------------------
    # Homepage content
    # ------------------------------------------------------------------
    def _church_home_slides(self, limit=8):
        return self.env['church.news.article'].sudo()._church_home_slides(limit=limit)

    def _church_home_agenda(self, limit=6):
        return self.env['church.activity'].sudo()._church_home_agenda(limit=limit)

    def _church_home_news(self, limit=3):
        return self.env['church.announcement'].sudo()._church_home_news(limit=limit)

    def _church_home_media(self, limit=8):
        return self.env['church.homepage.media'].sudo()._church_home_media(limit=limit)

    # ------------------------------------------------------------------
    # SEO
    # ------------------------------------------------------------------
    def _church_home_schema(self):
        config = self._church_home_config()
        contact = config['contact']
        company = self.company_id.sudo()
        partner = company.partner_id
        base_url = self.env['ir.config_parameter'].sudo().get_param(
            'web.base.url', '').rstrip('/')
        payload = {
            '@context': 'https://schema.org',
            '@type': 'Church',
            'name': self.name,
            'description': config['subtitle'],
            'url': base_url,
        }
        if base_url:
            payload['logo'] = base_url + '/web/image/website/%s/logo' % self.id
        if contact['phone']:
            payload['telephone'] = contact['phone']
        if contact['email']:
            payload['email'] = contact['email']
        if contact['address']:
            lines = [line.strip() for line in contact['address'].splitlines() if line.strip()]
            payload['address'] = {
                '@type': 'PostalAddress',
                'streetAddress': ', '.join(lines[:-1]) if len(lines) > 1 else lines[0],
                'addressLocality': partner.city or '',
                'postalCode': partner.zip or '',
                'addressCountry': partner.country_id.code or '',
            }
        socials = [social['url'] for social in self._church_socials()]
        if socials:
            payload['sameAs'] = socials
        return payload

    def _church_home_schema_json(self):
        return json_ld(self._church_home_schema())
