# -*- coding: utf-8 -*-

from odoo import http
from odoo.http import request


class ChurchNewsWebsite(http.Controller):
    """Public pages for the church's own news and announcements."""

    PER_PAGE = 9

    @http.route(
        ['/church-news', '/church-news/page/<int:page>'],
        type='http', auth='public', website=True, sitemap=True,
    )
    def church_news(self, page=1, **kwargs):
        announcement = request.env['church.announcement'].sudo()
        domain = announcement._church_public_domain()
        total = announcement.search_count(domain)
        pages = max(1, -(-total // self.PER_PAGE))
        page = max(1, min(page, pages))
        offset = (page - 1) * self.PER_PAGE
        records = announcement.search(
            domain, limit=self.PER_PAGE, offset=offset,
            order='is_pinned desc, published_date desc, id desc',
        )
        return request.render('church_theme.church_news_page', {
            'posts': [record._church_card() for record in records],
            'total': total,
            'page': page,
            'pages': list(range(1, pages + 1)),
            'has_prev': page > 1,
            'has_next': page < pages,
        })

    @http.route(
        '/church-news/<int:announcement_id>',
        type='http', auth='public', website=True,
    )
    def church_news_detail(self, announcement_id, **kwargs):
        domain = request.env['church.announcement']._church_public_domain()
        post = request.env['church.announcement'].sudo().search(
            [('id', '=', announcement_id)] + domain, limit=1)
        if not post:
            return request.not_found()
        return request.render('church_theme.church_news_detail', {
            'post': post,
            'card': post._church_card(),
        })
