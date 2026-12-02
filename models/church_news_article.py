# -*- coding: utf-8 -*-

from odoo import api, models

from ..utils import short_text, to_local


class ChurchNewsArticle(models.Model):
    """Expose aggregated Christian news to the church homepage slider."""

    _inherit = 'church.news.article'

    @api.model
    def _church_home_slides(self, limit=8):
        articles = self.sudo().search([], order='published_date desc', limit=limit)
        slides = []
        for article in articles:
            local_date = to_local(self.env, article.published_date)
            categories = article.category_ids
            slides.append({
                'id': article.id,
                'title': article.title,
                'url': article.original_url,
                'source': article.source_id.name or '',
                'category': categories[:1].name or 'News',
                'category_key': categories[:1].slug or '',
                'date': local_date.strftime('%d %b %Y') if local_date else '',
                'date_short': local_date.strftime('%d %b') if local_date else '',
                'summary': short_text(article.summary, 150),
                'tags': categories.mapped('name')[:3],
            })
        return slides
