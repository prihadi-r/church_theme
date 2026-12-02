# -*- coding: utf-8 -*-

from odoo import api, fields, models

from ..utils import short_text, to_local


class ChurchAnnouncement(models.Model):
    """The church's own news and announcements.

    Deliberately separate from ``church.news.article`` (the aggregated
    worldwide Christian news): these are the notices the church writes itself
    and shows on the homepage and on ``/church-news``.
    """

    _name = 'church.announcement'
    _description = 'Church Announcement'
    _order = 'is_pinned desc, published_date desc, id desc'

    name = fields.Char(string='Title', required=True, translate=True)
    category = fields.Selection(
        selection=[
            ('announcement', 'Announcement'),
            ('event', 'Event'),
            ('community', 'Community'),
            ('mission', 'Mission'),
            ('testimony', 'Testimony'),
        ],
        string='Category',
        default='announcement',
        required=True,
    )
    published_date = fields.Datetime(
        string='Published on',
        default=fields.Datetime.now,
        required=True,
        help='Announcements dated in the future stay hidden until that date.',
    )
    summary = fields.Text(
        string='Summary',
        help='One or two sentences used on the homepage cards. Leave empty to '
             'use the beginning of the body instead.',
    )
    body = fields.Html(string='Body', sanitize=True)
    image = fields.Image(
        string='Cover image',
        max_width=1920,
        max_height=1280,
        attachment=True,
    )
    is_published = fields.Boolean(string='Published', default=True)
    is_pinned = fields.Boolean(
        string='Pin on homepage',
        help='Pinned announcements are listed first.',
    )
    sequence = fields.Integer(default=10)

    # ------------------------------------------------------------------
    # Website helpers
    # ------------------------------------------------------------------
    @api.model
    def _church_public_domain(self):
        return [
            ('is_published', '=', True),
            ('published_date', '<=', fields.Datetime.now()),
        ]

    def get_absolute_url(self):
        self.ensure_one()
        return '/church-news/%s' % self.id

    def _church_card(self):
        """Normalised values used by the QWeb card template."""
        self.ensure_one()
        labels = dict(self._fields['category'].selection)
        local_date = to_local(self.env, self.published_date)
        return {
            'id': self.id,
            'title': self.name,
            'category': labels.get(self.category, self.category),
            'category_key': self.category or 'announcement',
            'date': local_date.strftime('%d %B %Y') if local_date else '',
            'date_short': local_date.strftime('%d %b') if local_date else '',
            'summary': short_text(self.summary or self.body, 150),
            'url': self.get_absolute_url(),
            'image_url': '/web/image/church.announcement/%s/image' % self.id
            if self.image else '',
        }

    @api.model
    def _church_home_news(self, limit=3):
        records = self.sudo().search(self._church_public_domain(), limit=limit)
        return [record._church_card() for record in records]
