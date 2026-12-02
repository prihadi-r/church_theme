# -*- coding: utf-8 -*-
"""Church Theme install / upgrade helpers.

The theme owns the public homepage, header and footer. On an existing database
the homepage view often still holds leftover Odoo demo content, and other
church modules may inject their own homepage blocks. This hook clears the
leftover demo page (only when nothing was authored), switches off the blocks
that this theme replaces, and copies an existing ``church_media`` catalogue
into ``church.homepage.media`` so nothing is lost.
"""

import json
import logging

_logger = logging.getLogger(__name__)

EMPTY_HOMEPAGE = (
    '<t name="Home" t-name="website.homepage">'
    '\n        <t t-call="website.layout">'
    "\n            <t t-set=\"pageName\" t-value=\"'homepage'\"/>"
    '\n            <div id="wrap" class="oe_structure oe_empty"/>'
    '\n        </t>'
    '\n    </t>'
)

# Homepage blocks replaced by this theme.
OBSOLETE_SECTION_XMLIDS = (
    'church_management.homepage_news',   # the old "Christianity News" button block
)

# Layout/homepage views from earlier versions of this theme. They stay in the
# database after an upgrade, so they are switched off explicitly.
OBSOLETE_THEME_VIEWS = (
    'church_theme.header_custom',
    'church_theme.footer_custom',
)

# Markup of homepage sections that this theme replaces. Views are matched on
# their markup as well as on their XML ID: a section can be *created after* the
# theme was installed (for example when church_management is upgraded later),
# in which case the install hook never saw it.
STALE_MARKERS = (
    'data-snippet="homepage_news"',
    'data-snippet="church_media_home"',
    'data-snippet="s_hero"',
    'data-snippet="s_features"',
    'data-snippet="s_events"',
    'data-snippet="s_cta"',
    'cm-home-section',
)

# Sections stored in the homepage record itself (saved in the editor) that this
# theme replaces. Removed from the stored arch when found.
STALE_SNIPPETS = {
    'homepage_news', 'church_media_home', 's_hero', 's_features', 's_events', 's_cta',
}
STALE_CLASSES = {'cm-home-section'}

# Models of the optional ``church_media`` module, in order of preference.
MEDIA_MODEL_CANDIDATES = ('church.media.item', 'church.media', 'church.media.entry')


def _disable_view(env, xmlid):
    view = env.ref(xmlid, raise_if_not_found=False)
    if view and view.active:
        view.active = False
        _logger.info("Church Theme: disabled obsolete view %s", xmlid)


def _disable_other_homepage_sections(env):
    """Switch off every homepage section that this theme replaces.

    Matches both by XML ID (known blocks) and by the markup of the view, so
    blocks that were installed after this theme are caught too.
    """
    for xmlid in OBSOLETE_SECTION_XMLIDS + OBSOLETE_THEME_VIEWS:
        _disable_view(env, xmlid)

    # Odoo keeps one ``website.homepage`` view per website, and modules that add
    # homepage sections inherit *those copies*, not only the base view. Scan
    # every copy, otherwise blocks added after the theme keeps rendering.
    homepages = env['ir.ui.view'].sudo().search([('key', '=', 'website.homepage')])
    if not homepages:
        return
    views = env['ir.ui.view'].sudo().search([('inherit_id', 'in', homepages.ids)])
    for view in views:
        if not view.active:
            continue
        key = view.key or ''
        arch = view.arch_db or ''
        stale = (
            key in OBSOLETE_SECTION_XMLIDS
            or key.startswith(('church_media.', 'church_homepage.'))
            or any(marker in arch for marker in STALE_MARKERS)
        )
        if stale:
            view.active = False
            _logger.info(
                "Church Theme: disabled homepage section %s (view %s)", key or '?', view.id)


def _strip_stale_sections(arch):
    """Remove replaced section blocks from a stored homepage arch.

    Returns ``(new_arch, removed_count)``. Parsing failures keep the arch as is;
    the caller never loses content it cannot understand.
    """
    if not arch or not any(marker in arch for marker in STALE_MARKERS):
        return arch, 0
    try:
        from lxml import html as lxml_html
    except Exception:  # pragma: no cover - lxml is an Odoo dependency
        return arch, 0
    try:
        root = lxml_html.fragment_fromstring(arch, create_parent='div')
    except Exception:
        return arch, 0
    removed = 0
    for section in list(root.iter('section')):
        snippet = section.get('data-snippet') or ''
        classes = set((section.get('class') or '').split())
        if snippet in STALE_SNIPPETS or classes & STALE_CLASSES:
            parent = section.getparent()
            if parent is not None:
                parent.remove(section)
                removed += 1
    if not removed:
        return arch, 0
    return ''.join(
        lxml_html.tostring(child, encoding='unicode') for child in root
    ), removed


def _strip_stored_homepages(env):
    """Remove replaced sections that were saved into the homepage record."""
    views = env['ir.ui.view'].sudo().search([('key', '=', 'website.homepage')])
    changed = False
    for view in views:
        env.cr.execute("SELECT arch_db FROM ir_ui_view WHERE id = %s", (view.id,))
        row = env.cr.fetchone()
        data = row[0] if row else None
        if not data:
            continue
        if isinstance(data, str):
            try:
                data = json.loads(data)
            except ValueError:
                data = {'en_US': data}
        if not isinstance(data, dict):
            continue
        for lang, arch in list(data.items()):
            if not isinstance(arch, str):
                continue
            new_arch, removed = _strip_stale_sections(arch)
            if removed:
                data[lang] = new_arch
                changed = True
                _logger.info(
                    "Church Theme: removed %s old section(s) from homepage %s [%s]",
                    removed, view.id, lang)
        if changed:
            env.cr.execute(
                "UPDATE ir_ui_view SET arch_db = %s::jsonb WHERE id = %s",
                (json.dumps(data), view.id),
            )
    if changed:
        env.registry.clear_cache()


def _homepage_has_content(arch):
    """True when the stored homepage holds real, authored content.

    Empty demo pages contain no visible text; only those are reset. A page the
    church wrote by hand always has text and is therefore never overwritten.
    """
    if not arch:
        return False
    try:
        from odoo.tools import html2plaintext
        text = html2plaintext(arch).strip()
    except Exception:  # pragma: no cover - defensive
        text = arch
    text = text.replace('&nbsp;', ' ').strip()
    if len(text) > 40:
        return True
    lowered = arch.lower()
    return any(marker in lowered for marker in ('<img', '<video', '<iframe'))


def _reset_homepages(env):
    views = env['ir.ui.view'].sudo().search([('key', '=', 'website.homepage')])
    if not views:
        return
    langs = env['res.lang'].sudo().search([('active', '=', True)]).mapped('code') or []
    if 'en_US' not in langs:
        langs = ['en_US'] + langs
    arch_json = json.dumps({lang: EMPTY_HOMEPAGE for lang in langs})
    reset = False
    for view in views:
        if _homepage_has_content(view.arch_db):
            _logger.info("Church Theme: keeping authored homepage of view %s", view.id)
            continue
        # Raw SQL on the translated JSONB column: writing the HTML through the
        # ORM validates every language and fails on the empty ones.
        env.cr.execute(
            "UPDATE ir_ui_view SET arch_db = %s::jsonb WHERE id = %s",
            (arch_json, view.id),
        )
        reset = True
    if reset:
        env.registry.clear_cache()


def _media_field(available, candidates):
    for name in candidates:
        if name in available:
            return name
    return None


def _first_value(record, available, candidates):
    for name in candidates:
        if name in available:
            value = record[name]
            if value:
                return value
    return False


def _import_media_from_church_media(env):
    """Copy an existing ``church_media`` catalogue into our own model.

    The optional ``church_media`` module is not a dependency: when it is
    installed its records are read defensively (field names are discovered
    from the model itself) and one copy is created per item. Anything that
    cannot be matched is skipped and reported in the log.
    """
    Media = env['church.homepage.media'].sudo()
    if Media.search_count([]):
        return 0

    source_model = next((name for name in MEDIA_MODEL_CANDIDATES if name in env), None)
    if not source_model:
        return 0

    Source = env[source_model].sudo()
    available = set(Source.fields_get().keys())
    name_f = _media_field(available, ('name', 'title'))
    url_f = _media_field(available, ('url', 'external_url', 'link', 'video_url', 'media_url'))
    if not name_f or not url_f:
        _logger.info(
            "Church Theme: %s has no usable title/url field, media import skipped",
            source_model,
        )
        return 0

    imported = 0
    for item in Source.search([], order='id'):
        try:
            title = item[name_f]
            url = item[url_f]
            if not title or not url:
                continue
            active_field = _media_field(available, ('active',))
            values = {
                'name': title,
                'external_url': url,
                'active': item[active_field] if active_field else True,
            }
            platform = _first_value(item, available, ('platform', 'channel', 'source'))
            if platform:
                platform = str(platform).lower()
                values['platform'] = (
                    platform if platform in dict(Media._fields['platform'].selection)
                    else 'other'
                )
            kind = _first_value(item, available, ('media_kind', 'media_type', 'kind', 'type'))
            if kind:
                kind = str(kind).lower()
                values['media_kind'] = (
                    kind if kind in dict(Media._fields['media_kind'].selection) else 'video'
                )
            account = _first_value(item, available, ('account_id', 'account', 'channel_name'))
            if account:
                values['account'] = account.name if hasattr(account, 'name') else str(account)
            date = _first_value(item, available, ('media_date', 'published_date', 'publish_date', 'date'))
            if date:
                values['media_date'] = date
            thumbnail = _first_value(item, available, ('thumbnail', 'image', 'cover'))
            if thumbnail:
                values['thumbnail'] = thumbnail
            if not Media.search_count([('name', '=', title), ('external_url', '=', url)]):
                Media.create(values)
                imported += 1
        except Exception as error:  # pragma: no cover - defensive
            _logger.warning(
                "Church Theme: could not import media item %s: %s", item.id, error)
    if imported:
        _logger.info(
            "Church Theme: imported %s media item(s) from %s", imported, source_model)
    return imported


def post_init_hook(env):
    """Prepare the database right after install / upgrade."""
    _disable_other_homepage_sections(env)
    _strip_stored_homepages(env)
    _reset_homepages(env)
    _import_media_from_church_media(env)
    env.registry.clear_cache()
