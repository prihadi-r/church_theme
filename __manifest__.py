{
    'name': 'Church Theme',
    'version': '1.2.1',
    'category': 'Website/Theme',
    'summary': 'Clean church website theme with a full homepage: hero, Christian '
               'news slider, church agenda & news, and a multimedia carousel.',
    'description': """
Church Theme (Odoo 18)
======================

A warm, bright public website for a church, built on the Odoo Website
Builder. The theme owns the header, footer and homepage, and brings the content
models the homepage needs.

Homepage
--------
* **Hero** — wordmark, welcome line, service times, and two calls to action.
* **Welcome strip** — service times, address + map, first-visit help.
* **About** — a short "who we are" block with a line-art sanctuary illustration.
* **Christian news** — a slider carousel of the latest articles collected by
  ``church_management`` (``church.news.article``).
* **Church agenda & news** — the middle section: the next confirmed church
  activities (``church.activity``) plus the church's own announcements
  (``church.announcement``).
* **Multimedia** — a featured video with a click-to-play facade and a carousel
  of YouTube / Instagram / TikTok / Facebook items.
* **Ministries** and a **first-visit call to action**.

Header, footer and pages
------------------------
* Church wordmark header with a mobile menu and a *Plan a visit* button.
* Four-column footer: about, explore, service times, address and contact.
* A styled ``/about`` page; ``/church-news`` list and detail pages.

Content and configuration
-------------------------
* Church news in **Church ▸ Church News**; media in **Church ▸ Church Media**;
  page copy, service times, links and WhatsApp in
  **Website ▸ Configuration ▸ Settings ▸ Church Homepage**.
* Every section is a QWeb template registered in the Website Builder palette.

This theme supersedes the old hero/features/events/CTA homepage and the separate
``church_homepage`` addon (folded into the theme in version 1.1.0).

Version 1.1.2 adds a "Remove demo content" action in Website Settings.
Version 1.1.1 makes the homepage cleanup robust: it also removes old
homepage blocks that were installed or upgraded *after* this theme, and can be
re-run from Website Settings.
""",
    'author': 'Prihadi',
    'website': 'https://church.gosyen.love',
    'license': 'LGPL-3',
    'depends': [
        'website',
        'church_management',
    ],
    'data': [
        'security/ir.model.access.csv',
        'data/theme_data.xml',
        'views/church_announcement_views.xml',
        'views/church_media_views.xml',
        'views/res_config_settings_views.xml',
        'views/layout.xml',
        'views/homepage.xml',
        'views/church_news_templates.xml',
        'views/snippets.xml',
        'views/pages.xml',
    ],
    'demo': [
        'demo/church_announcement_demo.xml',
        'demo/church_media_demo.xml',
        'demo/church_activity_demo.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            'church_theme/static/src/scss/primary_variables.scss',
            'church_theme/static/src/scss/styles.scss',
            'church_theme/static/src/js/theme.js',
        ],
    },
    'post_init_hook': 'post_init_hook',
    'installable': True,
    'application': False,
    'auto_install': False,
}
