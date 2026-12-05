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
| `images/hero-poster.jpg` | First frame of the hero shot, shown while frames load |
| `images/working.jpg` | Fallback for "What I do" if the desk frames are off |
| `images/work/*.webp` | Screens of Zabnh, Axis Pay and my products, used in the story, the cards and the hover preview |
| `videos/*.mp4` | Short screen recordings of the live sites, played in the project cards on hover |
| `images/og.jpg` | 1200×630 share image for link previews |
| `images/brand/` | HR monogram (`logo-mark.svg`) and the 180px touch icon |
| `favicon.svg` | Same monogram, for the browser tab |
| `frames/hero/*.webp` | Full-bleed studio shot with code screens behind me, played by scroll |
| `frames/desk/*.webp` | Me coding, behind "What I do", played by scroll |

Both clips are 10s image-to-video shots (Kling v2.6) that start from stills
made with Nano Banana 2 from my photos: a studio portrait in front of code
screens for the hero (slow push-in) and a desk scene for What I do. Set `HERO.count` or `DESK.count` in the script to `0` to fall
back to the still images.

## Logo

An H and an R sharing one stem, in the accent gold on a dark rounded square.
It's drawn with five strokes, so it stays sharp from the 16px tab icon up.

## Metadata

Title, description, Open Graph and Twitter card tags point at `images/og.jpg`,
and a JSON-LD `Person` block lists the job, company and profiles. Image and
canonical URLs are absolute and point at haleem.framecasts.com.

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

It runs at https://haleem.framecasts.com, as its own nginx container on the
Framecast VPS behind the shared Caddy (see `/srv/apps/README.md` on the
server). To ship the current folder:

```bash
./deploy/deploy.sh
```

It's plain static files, so any static host works too.
