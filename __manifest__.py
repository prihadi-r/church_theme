{
    'name': 'Church Theme',
    'version': '1.0.1',
    'category': 'Website/Theme',
    'summary': 'Clean corporate website theme with custom colors, fonts, header/footer layouts and landing page blocks.',
    'description': """
Church Theme
============

A clean, corporate-style custom theme for the Odoo 18 website builder.

Features
--------
* Custom brand colors and typography (Google Fonts)
* Custom header and footer layouts
* Reusable landing page blocks (hero, features, events, call-to-action)
* Fully compatible with the Odoo Website Builder drag & drop editor
""",
    'author': 'Your Company',
    'website': 'https://www.example.com',
    'license': 'LGPL-3',
    'depends': ['website'],
    'post_init_hook': 'post_init_hook',
    'data': [
        'data/theme_data.xml',
        'views/layout.xml',
        'views/snippets.xml',
        'views/homepage.xml',
        'views/pages.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            'church_theme/static/src/scss/primary_variables.scss',
            'church_theme/static/src/scss/styles.scss',
        ],
    },
    'installable': True,
    'application': False,
    'auto_install': False,
}
