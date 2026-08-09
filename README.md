# Darash — Church Theme (Odoo 18)

A clean, corporate-style **website theme for Odoo 18**, designed for churches and
faith-based communities. It layers a custom header, footer, landing-page blocks and
brand styling on top of the standard Odoo Website Builder — everything stays fully
editable with drag & drop.

![Odoo](https://img.shields.io/badge/Odoo-18.0-714B67?style=for-the-badge&logo=odoo&logoColor=white)
![Version](https://img.shields.io/badge/Version-1.0.1-9a7b4f?style=for-the-badge)
![SCSS](https://img.shields.io/badge/SCSS-CSS-8A2BE2?style=for-the-badge)
![Google Fonts](https://img.shields.io/badge/Fonts-Poppins%20%7C%20Inter-4285F4?style=for-the-badge&logo=googlefonts&logoColor=white)
![GitHub Copilot](https://img.shields.io/badge/Built%20with-GitHub%20Copilot-000000?style=for-the-badge&logo=githubcopilot&logoColor=white)
![License](https://img.shields.io/badge/License-LGPL--3-blue?style=for-the-badge)

---

## Features

- **Custom header & footer** — themed navigation that still uses Odoo's own menu
  system (menus, dropdowns, mega-menus, login links and responsive mobile header all
  keep working out of the box).
- **Brand colors & typography** — Poppins + Inter loaded from Google Fonts, with the
  whole palette (charcoal / gold) defined in one SCSS file for easy re-branding.
- **Reusable landing page blocks** (registered in the builder's Snippets palette):
  - **Hero** — welcome banner with call-to-action
  - **Features** — "What we offer" cards
  - **Events** — upcoming events cards
  - **Call to Action** — "Come as you are" banner
- **Pre-built homepage** — assembles all four blocks automatically on install.
- **Fully editable** — every section remains a normal website snippet you can drag,
  drop, reorder and restyle in the Website Builder.

---

## Project structure

```
church_theme/
├─ __manifest__.py            Module manifest (dependencies, data, assets)
├─ __init__.py                Imports hooks (post_init_hook clears leftover demo homepage)
├─ data/
│  └─ theme_data.xml          Sets the custom header/footer as website defaults
├─ views/
│  ├─ layout.xml              Custom header & footer templates
│  ├─ snippets.xml            Landing-page snippets + builder palette registration
│  ├─ homepage.xml            Pre-built homepage assembling the snippets
│  └─ pages.xml               About & Events pages + menu items
└─ static/
   ├─ description/
   │  ├─ index.html           Theme description page (shown in the App store)
   │  └─ icon.png             Theme icon
   └─ src/
      ├─ img/                 SVG thumbnails for the snippets
      └─ scss/
         ├─ primary_variables.scss   Colors, fonts, radii, button styles
         └─ styles.scss              Additional theme styles
```

---

## Installation

1. Copy the `church_theme` folder into one of Odoo's **addons** directories.
2. Update the addons path so Odoo can find it (Apps → Settings → *Addons Path*).
3. Update the module list (`Apps` → *Update Apps List*).
4. Install **Church Theme** from the Apps list. It depends on the `website` module
   and will be offered when installing the Website app.

> Tip: on a server you can install with
> `odoo -u church_theme -d <database>` to load the theme's data.

---

## Customization

All branding lives in `static/src/scss/primary_variables.scss`:

```scss
$o-cc1-brand: #1f2a44;   // Primary brand color (deep navy)
$o-cc2-brand: #3a5a8c;   // Secondary brand color (soft blue)
$o-cc3-brand: #f4c430;   // Accent color (warm gold)
```

- **Colors** — change the `$o-cc*-brand` values and the palette updates everywhere.
- **Fonts** — the Google Fonts `<link>`/`@import` and the `$o-theme-fonts` map control
  headings (`Poppins`) and body text (`Inter`).
- **Header / footer content** — edit `views/layout.xml` (or directly in the Website
  Builder, since they're editable structures).
- **Snippets** — adjust markup in `views/snippets.xml`; thumbnails live in
  `static/src/img/`.

---

## Editing in the Website Builder

1. Open your website (`/`) and click **Edit**.
2. The **Customize** panel lets you switch header/footer templates.
3. Open the **Snippets** panel and drag the Church blocks (Hero, Features, Events,
   Call to Action) onto any page.
4. Click any block to restyle it with Odoo's standard options.

---

## Publishing notes

- Snippet thumbnails are simple SVG placeholders — replace them with real screenshots
  before publishing the theme to the Odoo App Store.
- Replace the placeholder contact details, service times and links with your own.
- The frontend SCSS is loaded through the `assets` key in `__manifest__.py`
  (the modern Odoo 18 way). Do not add SCSS via a `<data inherit_id="web.assets_frontend">`
  file, as that approach is not supported in Odoo 18.

---

## License

`LGPL-3`
