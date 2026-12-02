<p align="center">
  <img src="docs/screenshots/banner.png" alt="Darash — Church Theme for Odoo 18" width="100%">
</p>

<h1 align="center">Darash · Church Theme</h1>

<p align="center">
  <strong>A warm, bright church website theme for Odoo 18.</strong><br>
  Homepage, header, footer, About page, Christian news, church agenda &amp; news,
  and a multimedia carousel — in one theme.
</p>

<p align="center">
  <a href="#-highlights">Highlights</a> ·
  <a href="#-screenshots">Screenshots</a> ·
  <a href="#-whats-inside">What's inside</a> ·
  <a href="#-installation">Installation</a> ·
  <a href="#-configuration">Configuration</a> ·
  <a href="#-content">Content</a> ·
  <a href="#-roadmap">Roadmap</a> ·
  <a href="#-license">License</a>
</p>

<p align="center">
  <img alt="Odoo 18" src="https://img.shields.io/badge/Odoo-18.0-714B67?style=for-the-badge&amp;logo=odoo&amp;logoColor=white">
  <img alt="Version 1.2.1" src="https://img.shields.io/badge/version-1.2.1-a8553a?style=for-the-badge">
  <img alt="License LGPL-3" src="https://img.shields.io/badge/license-LGPL--3-3b82f6?style=for-the-badge">
  <img alt="SCSS" src="https://img.shields.io/badge/styles-SCSS-8a2be2?style=for-the-badge&amp;logo=sass&amp;logoColor=white">
  <img alt="PostgreSQL 16" src="https://img.shields.io/badge/PostgreSQL-16-336791?style=for-the-badge&amp;logo=postgresql&amp;logoColor=white">
</p>

<p align="center">
  <a href="https://church.gosyen.love"><img alt="Live site" src="https://img.shields.io/badge/live-church.gosyen.love-b58a4f?style=flat-square"></a>
  <img alt="PRs welcome" src="https://img.shields.io/badge/PRs-welcome-brightgreen?style=flat-square">
  <img alt="Made for churches" src="https://img.shields.io/badge/made%20for-churches-9a7b4f?style=flat-square">
</p>

---

## ✨ Highlights

- **A complete church homepage** — hero, service times, welcome strip, About,
  Christian news slider, church agenda &amp; news, multimedia carousel,
  ministries and a first-visit call to action.
- **Real content, not placeholders** — the news slider reads
  `church.news.article` (collected by `church_management`), the agenda reads
  confirmed `church.activity` rows, and the church's own announcements live in
  a dedicated model with public `/church-news` pages.
- **Two native carousels** — scroll-snap based, keyboard accessible, no
  framework, no jQuery; YouTube loads only after a click.
- **Church identity everywhere** — wordmark header with mobile menu, a
  *Plan a visit* button, and a four-column footer with service times and map.
- **Everything editable in Odoo** — copy, service times, links, WhatsApp and
  contact details in *Website ▸ Settings*; announcements and media in the
  *Church* menu.
- **Website Builder ready** — every section is a QWeb template registered in the
  **Structure** group of the snippets palette.

---

## 📸 Screenshots

<table>
  <tr>
    <td width="72%">
      <img src="docs/screenshots/home-desktop.jpg" alt="Homepage — desktop">
      <br><sub><b>Homepage</b> — hero, service times, about, news slider</sub>
    </td>
    <td width="28%">
      <img src="docs/screenshots/home-mobile.jpg" alt="Homepage — mobile">
      <br><sub><b>Mobile</b> — same content, stacked</sub>
    </td>
  </tr>
</table>

<table>
  <tr>
    <td width="50%">
      <img src="docs/screenshots/agenda.jpg" alt="Church agenda and news section">
      <br><sub><b>Church agenda &amp; news</b> — the middle of the page</sub>
    </td>
    <td width="50%">
      <img src="docs/screenshots/christian-news.jpg" alt="Christian news carousel">
      <br><sub><b>Christian news</b> — carousel with sources and categories</sub>
    </td>
  </tr>
  <tr>
    <td width="50%">
      <img src="docs/screenshots/media.jpg" alt="Multimedia section">
      <br><sub><b>Multimedia</b> — featured video + channel carousel</sub>
    </td>
    <td width="50%">
      <img src="docs/screenshots/about.jpg" alt="About page">
      <br><sub><b>About page</b> — <code>/about</code></sub>
    </td>
  </tr>
</table>

<details>
  <summary><b>More screenshots</b> — church news page, full homepage, before/after</summary>
  <br>
  <p align="center">
    <img src="docs/screenshots/church-news.jpg" alt="Church news page" width="720">
  </p>
  <p align="center">
    <img src="docs/screenshots/before-after.jpg" alt="Before and after" width="100%">
  </p>
  <p align="center">
    <img src="docs/screenshots/home-desktop-full.jpg" alt="Full homepage" width="720">
  </p>
</details>

---

## 🧱 What's inside

### Homepage

| # | Section | What it answers |
| - | ------- | --------------- |
| 1 | **Hero** — wordmark, welcome line, headline, service times, two CTAs | *Where am I, and am I welcome?* |
| 2 | **Welcome strip** — service times, address + map, first-visit help | *When and where?* |
| 3 | **About** — short story and three convictions | *Is this for me?* |
| 4 | **Christian news** — carousel of the latest aggregated articles | *What is happening in the wider Church?* |
| 5 | **Church agenda &amp; news** — next activities + own announcements | *What is happening here?* |
| 6 | **Multimedia** — featured video + YouTube/Instagram/TikTok/Facebook carousel | *What does worship look like?* |
| 7 | **Ministries** — calendar, care cells, prayer, missions | *How do I get involved?* |
| 8 | **First visit** — CTA, service times, map, WhatsApp | *What happens if I come?* |

### Layout &amp; pages

| Piece | Notes |
| ----- | ----- |
| Header | Wordmark + cross mark, menu from Odoo, *Plan a visit* button, mobile menu |
| Top bar | Service times, phone, email, WhatsApp, *Visit us* |
| Footer | About, explore links, service times, address, contact, map, socials |
| `/about` | Styled About page with story, convictions and ministries |
| `/church-news` | Published church announcements, paginated |
| `/church-news/<id>` | Announcement detail with rich body and cover image |

### Content models

| Model | Menu | Used by |
| ----- | ---- | ------- |
| `church.announcement` | **Church ▸ Church News** | Middle section, `/church-news` |
| `church.homepage.media` | **Church ▸ Church Media** | Multimedia carousel |
| `church.news.article` | fetched by `church_management` | Christian news carousel |
| `church.activity` | events, sacraments, care cells, Sunday School | Agenda list |

---

## 🚀 Installation

### Requirements

| Requirement | Version / notes |
| ----------- | --------------- |
| Odoo | 18.0 — Community or Enterprise |
| Modules | `website`, `church_management` (installed automatically) |
| Python | `feedparser` — already required by `church_management` |
| Database | PostgreSQL 16 |

### 1. Add the theme to an addons path

```bash
git clone https://github.com/prihadi-r/church_theme.git /opt/odoo/addons/church_theme
```

The folder must sit next to `church_management`:

```text
addons/
├── church_management/
└── church_theme/
```

### 2. Install

```bash
odoo -d <database> -i church_theme --stop-after-init
```

### 3. Docker Compose

```yaml
services:
  web:
    volumes:
      - ./church_theme:/mnt/extra-addons/church_theme
```

```bash
docker compose stop web
docker compose run --rm -T web \
  odoo -d <database> -c /etc/odoo/odoo.conf -i church_theme --stop-after-init
docker compose start web
```

### 4. Open the site

The homepage is served at `/`. Configure the copy in
**Website ▸ Configuration ▸ Settings ▸ Church Homepage**.

> The theme is meant for a fresh site or a site whose homepage is still Odoo's
> demo page. It clears leftover demo content **only when the stored page has no
> authored text** — a hand-built page is never overwritten.

---

## 🔧 Configuration

**Website ▸ Configuration ▸ Settings ▸ Church Homepage**

| Setting | Default | Used by |
| ------- | ------- | ------- |
| Welcome line | *Welcome home* | Hero |
| Hero title | *A place to belong, believe, and become.* | Hero |
| Hero subtitle | *We are a family of faith…* | Hero, meta description, structured data |
| Footer tagline | *A church for every season of life.* | Footer |
| Service times | `09:00 \| Sunday Worship` … | Hero, welcome strip, footer, visit box |
| Church timezone | `Asia/Jakarta` | Agenda and news dates |
| Plan-a-visit link | `/contactus` | Header, hero, welcome strip, visit section |
| All-media link | `/church-media` | Multimedia section |
| WhatsApp number | *(empty)* | Top bar, visit section |
| Address / phone / email | *(company values)* | Top bar, welcome strip, footer, structured data |
| Map link | *(built from the address)* | Welcome strip, footer, visit box |

The homepage also outputs Open Graph/Twitter metadata and `Church` JSON-LD
built from these settings and the company address.

---

## 📚 Content

### Church news

**Church ▸ Church News**

| Field | Purpose |
| ----- | ------- |
| Title / Category | Card title and badge (Announcement, Event, Community, Mission, Testimony) |
| Published on | Future-dated items stay hidden until that date |
| Summary | One or two sentences for the cards |
| Body | Rich text on the detail page |
| Cover image | 16:9 or 4:3 landscape works best |
| Published / Pinned | Visibility, and pinned items come first |

### Church media

**Church ▸ Church Media**

| Field | Purpose |
| ----- | ------- |
| Title, Platform, Type | Card label and platform chip |
| Channel / account | For example *Darash Worship* |
| Link | Opens the item (YouTube, Instagram, TikTok, …) |
| Embed address | Optional — detected automatically for YouTube and Vimeo |
| Thumbnail | Optional — YouTube thumbnails are used automatically |
| Featured | Shown large with the video embedded |

---

## 🧩 Website Builder snippets

Each section is a normal snippet in the **Structure** group:

`Church Hero` · `Christian News` · `Church Agenda and News` ·
`Church Multimedia` · `Church Ministries` · `Visit Us`

Drag a section onto any page; it reads the same configuration and data.

---

## 🔁 Install &amp; upgrade behaviour

<details>
  <summary><b>What the hook does</b></summary>

  - Switches off Odoo's default header template (the theme ships its own).
  - Switches off the old `church_management` homepage block, any
    `church_media` / `church_homepage` homepage sections, and the header/footer
    of theme 1.0.x.
  - Clears leftover Odoo demo content from the homepage **only when the stored
    page has no authored text**.
  - Copies an existing `church_media` catalogue into `church.homepage.media`
    when that module is installed and the new model is empty (field names are
    discovered defensively; problems are logged, not raised).
  - Scans **every** `website.homepage` copy and its inherited views, and detects
    the replaced blocks by their markup as well, so sections added *after* the
    theme (a later `church_management` upgrade, a new `church_media` install)
    are caught too.
  - Runs the same preparation on upgrade through
    `migrations/1.1.0/post-migrate.py` and `migrations/1.1.1/post-migrate.py`.

</details>

---

## 🩺 Troubleshooting

<details>
  <summary><b>Demo announcements / media / agenda on a live site</b></summary>

  When the theme is installed in a database created **with demo data**, Odoo
  loads the theme's demo announcements, media items and agenda entries. Remove
  them on the live site:

  - **Website ▸ Configuration ▸ Settings ▸ Church Homepage ▸ Demo content ▸
    Remove demo content**, or
  - use the shell snippet in the deployment runbook.

  Only records whose XML ID belongs to `church_theme` are deleted; real church
  content is never touched. The news and media sections hide themselves when
  empty, and the agenda keeps showing real activities.
</details>



<details>
  <summary><b>Old blocks still appear above the hero</b></summary>

  Sections such as “Christianity News” (`church_management`) or “Church Media”
  (`church_media`) are inherited views of **every** `website.homepage` copy —
  Odoo keeps one copy per website. If those modules were installed or upgraded
  after this theme, their copies can stay active.

  Run the cleanup again:

  - **Website ▸ Configuration ▸ Settings ▸ Church Homepage ▸ Old homepage blocks
    ▸ Clean up now**, or
  - `odoo -d <db> -u church_theme --stop-after-init`, or
  - `odoo -d <db> -u church_theme --stop-after-init` (stop the Odoo
    service first if it runs under systemd).

  Then restart the web container (or reload the page) and check the homepage.

</details>

<details>
  <summary><b>The page looks unstyled</b></summary>

  The asset bundle did not rebuild. Restart the web container and check the log:

  ```bash
  docker compose restart web
  docker compose logs --tail=80 web | grep -i asset
  ```
</details>

<details>
  <summary><b><code>/about</code> or <code>/church-news</code> return 404</b></summary>

  The theme was installed but its data was not loaded. Upgrade it
  (`-u church_theme`); the pages and menus are created by the theme's data
  files, not by the Python code alone.
</details>

---

## 🎨 Customisation

The palette lives at the top of `static/src/scss/styles.scss`:

```scss
$ch-ink:        #3a2c24;   // espresso headings and body text
$ch-clay:       #a8553a;   // terracotta — buttons, links, accents
$ch-clay-deep:  #8f4a34;   // top bar
$ch-clay-dark:  #5c3428;   // footer
$ch-gold:       #c98a4b;   // amber details
$ch-sand:       #ead4ba;   // tinted sections (news)
$ch-paper:      #f8efe1;   // page background
$ch-serif:      "Cormorant Garamond", Georgia, serif;
$ch-sans:       "Inter", system-ui, sans-serif;
```

| What | Where |
| ---- | ----- |
| Colours, radii, shadows | `static/src/scss/styles.scss` |
| Odoo colour classes (`o_cc…`), font stacks | `static/src/scss/primary_variables.scss` |
| Fonts | `views/assets.xml` (Google Fonts `<link>`) |
| Hero / About artwork | `static/src/img/*.svg` |
| Homepage copy | Website Settings |
| Header, footer, top bar | `views/layout.xml` |
| Homepage sections | `views/homepage.xml` |

---

## ♿ Accessibility &amp; performance

- Native horizontal scrolling works without JavaScript; the script only adds
  arrows, dots and arrow-key support.
- `prefers-reduced-motion` is respected (smooth scrolling is disabled).
- Focus-visible outlines on links, buttons and carousels.
- Visible labels, `aria-label` / `aria-expanded`, semantic `<time>` elements.
- YouTube loads only after a click (click-to-play facade).
- No jQuery and no new frontend dependencies: one stylesheet and one small
  script.

---

## ✅ Compatibility

| Built and tested with | |
| --------------------- | --- |
| Odoo | 18.0 (20260803 build) |
| PostgreSQL | 16 |
| Browsers | Chrome, Firefox, Safari, Edge (last 2 versions) |
| Responsive | Verified at 390 / 768 / 1440 px, no horizontal overflow |

Verified on a fresh database and on upgrade: install/upgrade produce no errors,
all public pages return `200`, carousels and the mobile menu work, and the
browser console stays clean.

---

## 🧭 Roadmap

- [x] Homepage sections + Website Builder snippets
- [x] Church announcements model and `/church-news` pages
- [x] Multimedia carousel with YouTube / Instagram / TikTok / Facebook
- [x] Configurable copy, service times and links in Website Settings
- [x] Open Graph, Twitter cards and `Church` JSON-LD
- [ ] Indonesian (ID) and English (EN) copy variants
- [ ] Optional “This Sunday” banner driven by the next event
- [ ] Newsletter sign-up block (`mass_mailing`)

Ideas and pull requests are welcome — see [Contributing](#-contributing).

---

## 🚩 Release &amp; tags

Current release: **v1.2.1** — *church theme 1.2.1 (Odoo 18)*.

```bash
git tag -a v1.2.1 -m "Church Theme 1.2.1 — calmer warm palette"
git push origin v1.2.1
```

Release notes are in the [changelog](#-changelog). Suggested GitHub topics for
this repository:

```text
odoo  odoo-18  odoo-addon  church  church-management  website-theme
qweb  scss  website-builder  postgresql
```

---

## 🤝 Contributing

1. Fork the repository and create a branch:
   `git checkout -b feature/my-change`.
2. Keep changes focused; follow the existing template/SCSS naming.
3. Test on a fresh Odoo 18 database before opening a pull request.
4. Describe the change and include a screenshot for visual changes.

Bug reports and feature requests are welcome in the issue tracker — please
include the Odoo version and steps to reproduce.

---

## 📄 License

[LGPL-3](LICENSE) — consistent with Odoo's community addons.

<p align="center">
  <sub>Built for <b>Darash Church</b> · <a href="https://church.gosyen.love">church.gosyen.love</a></sub>
</p>

---

## 📝 Changelog

<details>
  <summary><b>1.2.1</b> — calmer warm palette</summary>

  - Toned the cream/sand surfaces down (page `#f8efe1`, sections `#ead4ba`) so the
    site no longer glares, while keeping the warm, bright character.
  - The hero and page heroes use a deeper sunlit gradient; cards use a warm
    off-white instead of pure white.
  - Multimedia band and footer slightly deepened for balance.

</details>

<details>
  <summary><b>1.2.0</b> — warm, bright palette</summary>

  - Replaced the near-black ink palette with espresso text, terracotta accents,
    amber details, sand and ivory surfaces.
  - The hero and the public page heroes are now light and sunlit instead of
    dark; the sanctuary line art is drawn in terracotta.
  - The multimedia band is terracotta instead of near-black; the footer is a
    warm clay brown; the top bar is terracotta.
  - Primary buttons and links are terracotta, with improved contrast.
  - Updated the Odoo colour map (`o_cc` classes) to the same palette.

</details>

<details>
  <summary><b>1.1.2</b> — remove demo content</summary>

  - New **Remove demo content** action in *Website ▸ Settings ▸ Church
    Homepage*: deletes the theme's demo announcements, media items and agenda
    entries (only records whose XML ID belongs to `church_theme`).

</details>

<details>
  <summary><b>1.1.1</b> — remove legacy homepage blocks reliably</summary>

  - The cleanup now deactivates the replaced homepage sections on **all**
    `website.homepage` copies, not only the base view — this is why
    “Christianity News” / “Church Media” could still render above the hero when
    `church_management` or `church_media` was updated after the theme.
  - Replaced sections are also detected by their markup, so blocks with
    different XML IDs (for example `church_media_home`) are caught.
  - Stored copies of replaced sections are stripped from the homepage arch.
  - New **Clean up now** button in *Website ▸ Settings ▸ Church Homepage*.
  - Upgrade migration `1.1.1` runs the cleanup automatically.

</details>

<details>
  <summary><b>1.1.0</b> — homepage, header/footer, church news, media</summary>

  - New homepage: hero, welcome strip, about, Christian news carousel, church
    agenda &amp; news, multimedia carousel, ministries, first-visit CTA.
  - New church header (wordmark, mobile menu, *Plan a visit*) and four-column
    footer replacing the 1.0.x layout.
  - New content: `church.announcement`, public `/church-news` pages,
    `church.homepage.media` with multi-platform embeds.
  - Homepage copy, service times and links configurable in Website Settings.
  - Open Graph, Twitter cards and `Church` JSON-LD.
  - Styled `/about` page.
  - The separate `church_homepage` addon is folded into the theme.

</details>

<details>
  <summary><b>1.0.1</b> — first release</summary>

  - Custom header and footer, hero/features/events/CTA snippets, brand palette.

</details>
