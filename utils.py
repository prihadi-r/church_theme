# -*- coding: utf-8 -*-
"""Small helpers shared by the homepage models and templates."""

import datetime
import re

import pytz
from markupsafe import Markup

from odoo import fields
from odoo.tools import html2plaintext

DEFAULT_TIMEZONE = 'Asia/Jakarta'


def get_church_timezone(env):
    """Timezone used to display church times (configurable)."""
    name = env['ir.config_parameter'].sudo().get_param(
        'church_home.timezone') or DEFAULT_TIMEZONE
    try:
        return pytz.timezone(name)
    except (pytz.UnknownTimeZoneError, AttributeError):
        return pytz.timezone(DEFAULT_TIMEZONE)


def to_local(env, value):
    """Convert a naive UTC datetime (or a date) to the church timezone."""
    if not value:
        return None
    if isinstance(value, str):
        value = fields.Datetime.to_datetime(value)
    elif not isinstance(value, datetime.datetime):
        value = datetime.datetime.combine(value, datetime.time.min)
    if value.tzinfo is None:
        value = pytz.utc.localize(value)
    return value.astimezone(get_church_timezone(env))


def short_text(value, limit=170):
    """Strip HTML and cut a piece of copy at a word boundary."""
    if not value:
        return ''
    text = html2plaintext(value)
    text = re.sub(r'\s+', ' ', text).strip()
    if len(text) <= limit:
        return text
    cut = text[:limit]
    if ' ' in cut:
        cut = cut.rsplit(' ', 1)[0]
    return cut.rstrip('.,;:-') + '…'


def json_ld(payload):
    """Serialize a JSON-LD payload for direct inclusion in a <script> tag."""
    import json
    text = json.dumps(payload, ensure_ascii=False)
    text = text.replace('<', '\\u003c').replace('>', '\\u003e').replace('&', '\\u0026')
    return Markup(text)
