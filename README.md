<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="logo/svg/hw101-lockup-horizontal-tagline-color-on-dark.svg">
    <img src="logo/svg/hw101-lockup-horizontal-tagline-color-on-light.svg" alt="HW101" width="420">
  </picture>
</p>

# HW101 brand

Logos, favicons, social images and design tokens for [hw101.me](https://hw101.me), the hardware hacking community in and around India: the people, the villages and the conversation.

![HW101 brand sheet](guidelines/hw101-brand-sheet@2x.png)

The mark is "1 0 1" cut out of the same flat-topped hexagon as [HEXGUARD](https://github.com/HexGuard-Security/hexguard-brand) and [HWDOJO](https://github.com/HexGuard-Security/hwdojo-brand). Its uprights are as wide as the HWDOJO torii posts.

| Folder | Contents |
|---|---|
| `logo/svg/` | Vector logos, transparent, text converted to outlines (no fonts needed) |
| `logo/png/` | The same logos as transparent PNGs at 3 sizes each |
| `favicon/` | `favicon.ico`, `favicon.svg`, PNG sizes, Apple and Android icons, `site.webmanifest`, `head-snippet.html` |
| `social/` | Profile images, banners, a share image and email logos, ready to upload |
| `guidelines/` | Brand sheet |
| `tokens/` | Colour, type and spacing tokens as CSS variables and JSON |
| `scripts/` | The generator that builds every file here |

## Which file to use

| Need | File |
|---|---|
| Website or forum header, dark background | `hw101-lockup-horizontal-color-on-dark.svg` |
| Website or forum header, light background | `hw101-lockup-horizontal-color-on-light.svg` |
| With the line "THE HARDWARE HACKING COMMUNITY" | `hw101-lockup-*-tagline-*.svg` |
| One-colour print, engraving, PCB silkscreen | `hw101-lockup-*-black.svg` / `-white.svg`, or `hw101-mark-black.svg` / `-white.svg` |
| Square spaces (slides, stickers, merch) | `hw101-lockup-stacked-*.svg` |
| Mark only | `hw101-mark-signal.svg` (orange), `-black`, `-white`, `-bone` |
| App icon or opaque tile | `hw101-app-icon-dark.svg` (orange on black) or `hw101-app-icon-signal.svg` (black on orange) |

Every lockup comes in four colour versions: `color-on-light` (orange mark, black text), `color-on-dark` (orange mark, bone text), `black` and `white`.

## Social images

| Platform | Upload |
|---|---|
| Profile photo (LinkedIn, GitHub, Instagram, X, YouTube, Discord) | `social/hw101-profile-image-1000x1000.png` (works with circle crops) |
| LinkedIn banner | `social/hw101-linkedin-banner-1584x396.png` |
| X header | `social/hw101-x-header-1500x500.png` |
| GitHub repo social preview | `social/hw101-github-social-preview-1280x640.png` |
| Default link preview (Open Graph) | `social/hw101-share-1200x630.png` |
| Email header | `social/hw101-email-logo-on-ink-600w.png` or `social/hw101-email-logo-on-white-600w.png` |

Every banner also comes as an `@2x` file for high-resolution screens. On LinkedIn and X the logo sits right of centre, because the profile photo covers the lower left of the banner. The email logos have a solid background, so they stay visible when a mail app switches to dark mode.

## Favicons

Copy everything in `favicon/` to the root of the website, then paste `favicon/head-snippet.html` into the page's `<head>`.

## Forum

Forum software usually asks for these:

| Slot | File |
|---|---|
| Header logo | `hw101-lockup-horizontal-color-on-dark.svg` (or `-color-on-light.svg` for the light theme) |
| Small square logo | `hw101-mark-signal.svg` |
| Mobile logo | `hw101-mark-signal.svg` |
| Favicon | `favicon.ico` and `favicon.svg` |
| Apple touch icon | `apple-touch-icon.png` |
| Default share image | `hw101-share-1200x630.png` |
| Email header logo | `hw101-email-logo-on-white-600w.png` |

Tokens: [`tokens/hw101.css`](tokens/hw101.css) as CSS variables (`--hw-*`), or [`tokens/tokens.json`](tokens/tokens.json) for software that takes a colour scheme instead of CSS.

- **Themes.** Dark is the default: Void page, Ink cards. Light uses Bone for the page and Paper for cards. Set `data-theme="light"` on `<html>`, or leave it unset to follow the reader's system setting.
- **Signal is for one thing at a time:** the main button, unread and new. Errors use `danger`, which is clearly redder than Signal, so an error never looks like something new.
- **Status:** `success`, `warning`, `danger`, `info`.
- **Tags:** eight muted colours, `tag-1` to `tag-8`, each with a matching `-bg`. Signal is never a tag colour.
- **Roles:** `role-admin` (Signal), `role-moderator`, `role-crew` (village crew), `role-speaker`, `role-member`.
- **Contrast:** every text colour meets WCAG AA (4.5:1) on both the page and card colours of its theme. In the light theme, links and small orange text use `link` (`#B33A0B`), never Signal.
- **Shape:** cards have 6 px corners and chips 4 px. HW101 is a little softer than its siblings, which are square.

## Colour

The family colours, shared by HEXGUARD, HWDOJO and HW101 ([`tokens/colors.css`](tokens/colors.css)):

| Name | Hex | Use |
|---|---|---|
| Void | `#000000` | Page background in the dark theme |
| Ink | `#121212` | Cards and panels on Void; text on light backgrounds |
| Bone | `#EDE9E1` | Page background in the light theme; text on dark |
| Paper | `#F7F5F0` | Cards and panels on Bone |
| Signal | `#FF5A1F` | The mark, the main button, unread. One or two touches per screen. |
| Stone (dark) | `#4D4840` | Secondary text on light |
| Stone (light) | `#A39C90` | Secondary text on dark |

Don't set small text in Signal on Bone or Paper.

## Type

- **Archivo**, ExtraBold (800), condensed (width 75), set in capitals: the wordmark, page and thread titles.
- **IBM Plex Sans**, 400 or 600: posts and lists. 16 px, line height 1.6, about 70 characters a line.
- **IBM Plex Mono**, 400 or 500: code, timestamps, counts and short labels in widely spaced capitals.

All are free on Google Fonts: [Archivo](https://fonts.google.com/specimen/Archivo), [IBM Plex Sans](https://fonts.google.com/specimen/IBM+Plex+Sans), [IBM Plex Mono](https://fonts.google.com/specimen/IBM+Plex+Mono).

## Rules

- Don't redraw, stretch, rotate, outline or add effects to the mark.
- Leave clear space around a logo at least as wide as one of the mark's uprights.
- Smallest sizes: 16 px for the mark, 24 px tall for a horizontal lockup.
- The wordmark is always set in capitals: HW101.

## The family

| Brand | Role | Kit |
|---|---|---|
| HEXGUARD | The company and its research | [hexguard-brand](https://github.com/HexGuard-Security/hexguard-brand) |
| HWDOJO | Structured learning in the browser | [hwdojo-brand](https://github.com/HexGuard-Security/hwdojo-brand) |
| HW101 | The people, the villages and the conversation | this repo |

## Rebuilding

Every file here is generated by `scripts/build.py`. See [`scripts/README.md`](scripts/README.md).

## Licence

These assets are shown publicly for reference. They are not open source: see [LICENSE](LICENSE).
