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
| `frames/orbit/001-120.webp` | The turn in the hero, played by scroll |

The turn is a 10s image-to-video clip (Kling v2.6) made from the portrait.
Only its first 6 seconds are used: 120 frames at 720px, background removed
per frame and cropped to the same box. The page plays them forward for the
first half of the hero and back for the second, so it ends facing front.
Set `ORBIT.count` in the script to `0` to fall back to the still portrait.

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
