# haleem-profile

My personal site. One page, dark and scroll-driven: who I am, how I got here
(from an intern at Spiritude building Zabnh to leading front end at Axis Pay),
what I do, the principles I work by and the things I've shipped.

## Stack

Plain HTML, CSS and JavaScript in a single `index.html`. No build step.

- [GSAP 3](https://gsap.com) + ScrollTrigger for the pinned, scrubbed sections
- [Lenis](https://lenis.darkroom.engineering) for smooth scrolling
- Big Shoulders Display, Geist and Geist Mono from Google Fonts

All three libraries load from a CDN. If they fail, or if the visitor has
`prefers-reduced-motion` turned on, the page falls back to a static layout.

## Images

| File | Used for |
| --- | --- |
| `images/portrait.png` | Hero cut-out, transparent background |
| `images/working.jpg` | Background of the "What I do" section |
| `frames/hero/*.webp` | Me in the hero, cut out, played by scroll |
| `frames/desk/*.webp` | Me coding, behind "What I do", played by scroll |

Both clips are 10s image-to-video shots (Kling v2.6). The hero one starts
from the portrait; the desk one starts from a still made with Nano Banana 2
from my photos. Hero frames have the background removed per frame and share
one crop box. Set `HERO.count` or `DESK.count` in the script to `0` to fall
back to the still images.

To swap the portrait, export a transparent PNG with the person cropped tight
and save it over `images/portrait.png`. Any height works; it's scaled to the
viewport.

## Colours

Picked from the hero photo: the background is the deep green-black of the
suit and the accent is the champagne gold of the tie and pocket square.
They're CSS variables at the top of `index.html` (`--bg`, `--accent`, ...).

## Running locally

```bash
python3 -m http.server 5174
```

Then open http://localhost:5174.

## Deploying

It's a static site, so any static host works. On Vercel:

```bash
vercel --prod
```
