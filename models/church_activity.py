# -*- coding: utf-8 -*-

from odoo import api, fields, models

from ..utils import to_local


class ChurchActivity(models.Model):
    """Expose the confirmed church calendar items to the homepage."""

    _inherit = 'church.activity'

    CONFIRMED_STATES = ('approved', 'done')
    TYPE_LABELS = {
        'event': 'Church Event',
        'baptism': 'Baptism',
        'marriage': 'Marriage',
        'care_cell': 'Care Cell',
        'pray': 'Prayer',
        'sunday_school': 'Sunday School',
    }

    def _church_is_public(self):
        """Same rule as the public /church-calendar page."""
        self.ensure_one()
        if self.activity_type == 'pray':
            return True
        return not self.state or self.state in self.CONFIRMED_STATES

    @api.model
    def _church_home_agenda(self, limit=6):
        """The next confirmed activities, falling back to the latest ones."""
        Activity = self.sudo()
        # Personal prayer requests belong to /church-pray, not to a public
        # agenda of church-wide events.
        domain = [
            ('activity_type', 'not in', ('musician', 'pray')),
            ('start', '!=', False),
        ]
        now = fields.Datetime.now()

        def public(records):
            return records.filtered(lambda record: record._church_is_public())

        upcoming = public(Activity.search(
            domain + [('start', '>=', now)], order='start asc', limit=limit * 4))
        upcoming_only = bool(upcoming)
        if len(upcoming) < limit:
            past = public(Activity.search(
                domain + [('start', '<', now)], order='start desc', limit=limit * 2))
            upcoming = upcoming | past
        items = []
        for activity in upcoming[:limit]:
            local = to_local(self.env, activity.start)
            label = self.TYPE_LABELS.get(activity.activity_type, activity.activity_type)
            items.append({
                'id': activity.id,
                'name': activity.name,
                'type_key': activity.activity_type,
                'type_label': label,
                'day': local.strftime('%d') if local else '',
                'month': local.strftime('%b') if local else '',
                'weekday': local.strftime('%A') if local else '',
                'time': local.strftime('%H:%M') if local else '',
                'partner': activity.partner_id.name or '',
                'url': '/church-calendar',
            })
        return {
            'items': items,
            'upcoming': upcoming_only,
        }
