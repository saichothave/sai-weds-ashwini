# Sai & Ashwini – Wedding Invitation

Static site. Open `index.html` in a browser, or host the folder on any static host (GitHub Pages, Netlify, etc.).

## Photos
- `images/groom.jpg`, `images/bride.jpg` – shown in the Bride & Groom arch frames
- `images/couple.jpg` – shown in the top banner arch frame

## Add later
- `images/hero.jpg` – optional background for the top banner
- Background music: YouTube embed of "Indian Wedding Classical Instrumental" by M8 MusicX (video id `9Jq-VLMMVA0`, set via `data-video` on `#ytPlayer` in `index.html`). The player is hidden; the music button plays/pauses it.


## Events (all at Sai Vitthala Lawns, Shirdi, Near Sai Teerth Theme Park)
- Engagement – 10 Feb 2027, 5:00 PM
- Haldi – 10 Feb 2027, 7:30 PM
- Wedding – 11 Feb 2027, 12:30 PM

Map: 19.772915, 74.477361

## Illustrations & animations

- `images/art-hero.webp`, `art-engagement.webp`, `art-haldi.webp`, `art-wedding.webp` are the couple's own generated illustrations (background removed) used in the hero and function cards.
- Animations (opening doors, twinkles, falling petals, rising hearts, shimmer text, hover tilt/shine, music equalizer) are pure CSS/JS in `css/style.css` and `js/main.js`.


## Variants

| URL | Variant |
|---|---|
| https://saichothave.github.io/sai-weds-ashwini/ | English, groom first (source of truth: `index.html`) |
| https://saichothave.github.io/sai-weds-ashwini/marathi/ | Marathi, groom first |
| https://saichothave.github.io/ashwini-weds-sai/ | Redirects to the English invitation |
| https://saichothave.github.io/ashwini-weds-sai/marathi/ | Redirects to the Marathi invitation |

The bride-first pages are currently turned off (`PUBLISH_BRIDE_FIRST = False` in the script), so the [ashwini-weds-sai](https://github.com/saichothave/ashwini-weds-sai) repo only holds redirect pages. Set it to `True` and rerun to bring them back.

Edit `index.html` only, then run `python tools/build_variants.py` and commit/push **both** repos. Marathi translations live in that script.
