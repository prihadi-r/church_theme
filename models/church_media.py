# -*- coding: utf-8 -*-

import re

from odoo import api, fields, models

from ..utils import to_local


YOUTUBE_RE = re.compile(
    r'(?:youtube\.com/(?:watch\?(?:.*&)?v=|embed/|shorts/|live/)|youtu\.be/)([\w-]{6,})'
)
VIMEO_RE = re.compile(r'vimeo\.com/(?:video/)?(\d+)')


class ChurchHomepageMedia(models.Model):
    """A YouTube / Instagram / TikTok item shown in the homepage slider."""

    _name = 'church.homepage.media'
    _description = 'Church Media Item'
    _order = 'is_featured desc, media_date desc, sequence, id desc'

    name = fields.Char(string='Title', required=True, translate=True)
    platform = fields.Selection(
        selection=[
            ('youtube', 'YouTube'),
            ('instagram', 'Instagram'),
            ('tiktok', 'TikTok'),
            ('facebook', 'Facebook'),
            ('vimeo', 'Vimeo'),
            ('other', 'Other'),
        ],
        string='Platform',
        default='youtube',
        required=True,
    )
    media_kind = fields.Selection(
        selection=[
            ('video', 'Video'),
            ('short', 'Short'),
            ('live', 'Live stream'),
            ('post', 'Post'),
        ],
        string='Type',
        default='video',
        required=True,
    )
    account = fields.Char(
        string='Channel / account',
        help='For example "Darash Worship". Shown under the title.',
    )
    media_date = fields.Date(string='Published on', default=fields.Date.context_today)
    external_url = fields.Char(
        string='Link',
        required=True,
        help='Where the item opens (YouTube video, Instagram post, ...).',
    )
    embed_url = fields.Char(
        string='Embed address',
        help='Optional. Filled in automatically for YouTube and Vimeo links. '
             'Other platforms are opened in a new tab instead.',
    )
    thumbnail = fields.Image(
        string='Thumbnail',
        max_width=1280,
        max_height=720,
        attachment=True,
    )
    description = fields.Text(string='Description')
    is_featured = fields.Boolean(
        string='Feature on the homepage',
        help='The featured item is shown large, with its video embedded.',
    )
    sequence = fields.Integer(default=10)
    active = fields.Boolean(default=True)

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------
    def _embed_src(self):
        """Return an embeddable URL for a video, or an empty string."""
        self.ensure_one()
        if self.embed_url:
            return self.embed_url
        url = self.external_url or ''
        if self.platform == 'youtube':
            match = YOUTUBE_RE.search(url)
            if match:
                return 'https://www.youtube-nocookie.com/embed/%s?rel=0' % match.group(1)
        if self.platform == 'vimeo':
            match = VIMEO_RE.search(url)
            if match:
                return 'https://player.vimeo.com/video/%s' % match.group(1)
        return ''

    def _youtube_thumbnail(self):
        self.ensure_one()
        if self.platform != 'youtube':
            return ''
        match = YOUTUBE_RE.search(self.external_url or '') or YOUTUBE_RE.search(
            self.embed_url or '')
        return 'https://i.ytimg.com/vi/%s/hqdefault.jpg' % match.group(1) if match else ''

    def _church_item(self, featured=False):
        self.ensure_one()
        labels = dict(self._fields['platform'].selection)
        local_date = to_local(self.env, self.media_date)
        return {
            'id': self.id,
            'title': self.name,
            'platform': labels.get(self.platform, self.platform),
            'platform_key': self.platform,
            'kind': dict(self._fields['media_kind'].selection).get(
                self.media_kind, self.media_kind),
            'account': self.account or '',
            'date': local_date.strftime('%d %b %Y') if local_date else '',
            'external_url': self.external_url,
            'embed_src': self._embed_src() if featured else '',
            'description': self.description or '',
            'image_url': ('/web/image/church.homepage.media/%s/thumbnail' % self.id
                          if self.thumbnail else self._youtube_thumbnail()),
        }

    @api.model
    def _church_home_media(self, limit=8):
        """Featured item + the latest items, ready for QWeb."""
        items = self.sudo().search([('active', '=', True)],
                                   limit=limit, order=self._order)
        if not items:
            return {'featured': None, 'items': []}
        featured = items.filtered('is_featured')[:1] or items[:1]
        others = items - featured
        return {
            'featured': featured._church_item(featured=True),
            'items': [item._church_item() for item in others],
            'count': len(items),
        }
