# 03 — Project 1: Frontend (Detailed)

> **Status: ✅ Completed.** This document describes the existing Positivus frontend in
> full so anyone can understand it without the original chat history.

---

## 🎯 Goal recap

A responsive, clean, user-friendly landing page for **Positivus**, a digital marketing
agency — built with **HTML + CSS + vanilla JS, no frameworks**.

---

## 📁 Files

| File | Role |
|---|---|
| `index.html` | The page markup (this is the live, maintained version) |
| `style.css` | All styles + responsive breakpoints + animations |
| `script.js` | All interactivity |
| `positivus-landing.html` | An earlier single-file version, kept for reference only |
| `assets/` | All images: logos, illustrations, team photos, service icons |

---

## 🧩 Page sections (in order, inside `index.html`)

1. **Navbar** (`<header class="navbar">`) — logo, desktop nav links, "Request a quote" CTA, hamburger button.
2. **Mobile nav overlay** (`#mobileNav`) — full-screen menu for small screens.
3. **Hero** (`#home`) — headline, subtext, "Book a consultation" button, hero illustration.
4. **Brands marquee** — infinitely scrolling row of client logos (amazon, Dribbble, HubSpot, Notion, Netflix, zoom).
5. **Services** (`#services`) — 6 service cards (SEO, PPC, Social Media, Email, Content, Analytics) in a 2-column grid.
6. **CTA** — "Let's make things happen" + "Get your free proposal".
7. **Case Studies** (`#about`) — 3 dark cards with results.
8. **Working Process** (`#process`) — 6-item **accordion**.
9. **Team** (`#team`) — 6 team member cards (3-col grid).
10. **Testimonials** (`#testimonials`) — **slider** with 5 quotes.
11. **Contact** (`#contact`) — the **contact form** (Say Hi / Get a Quote).
12. **Footer** — links, social icons, contact info, **newsletter subscribe form**.

---

## 🎨 Design system

| Token | Value | Used for |
|---|---|---|
| `--green` | `#B9FF66` | accents, highlights, active states, buttons |
| `--dark` | `#191A23` | text, dark sections, primary buttons |
| `--gray` | `#F3F3F3` | light card / section backgrounds |
| `--white` | `#ffffff` | page background |
| Font | **Space Grotesk** (300–700) | all text |
| Radius | `--r-xl: 45px`, `--r-md: 14px`, `--r-sm: 7px` | cards, buttons, pills |
| Shadow | `0 5px 0 #191A23` | the signature "hard" offset shadow on cards |

Button variants: `.btn-dark`, `.btn-outline`, `.btn-green` (all defined in `style.css`).

---

## ⚡ JavaScript features (`script.js`)

All code is wrapped in an IIFE (`(function(){ ... }())`) using `'use strict'`.

| Feature | What it does |
|---|---|
| **Navbar scroll shadow** | Adds `.scrolled` after 10px scroll |
| **Scroll-spy** | Highlights the nav link of the section currently in view |
| **Hamburger menu** | Opens/closes the mobile overlay; closes on link click, on Escape, locks body scroll while open |
| **Accordion** | "Working Process" — opens one panel at a time, rotates the `+` icon |
| **Testimonials slider** | Auto-play (5s), prev/next, clickable dots, touch/swipe, pause on hover, recalculates cards-per-view on resize (2 on desktop, 1 below 1024px) |
| **Contact form** | Validates email contains `@`; on success shows "Message Sent ✓" then resets |
| **Newsletter form** | Validates email; shows "Subscribed ✓" |
| **Scroll reveal** | `IntersectionObserver` fades/slides elements in as they enter the viewport |
| **Reduced motion** | Honors `prefers-reduced-motion` (disables marquee + reveal transitions) |

---

## 📱 Responsive behavior

Mobile-first principles with these key transitions:

- **≤ 1024px** — hamburger appears, desktop nav hides; hero stacks; services become 1 column; team becomes 2 columns; testimonial cards become full width.
- **≤ 768px** — section intros center; spacing shrinks (`--section: 80px`); team becomes 1 column; footer centers.
- **≤ 480px / ≤ 360px** — further font/spacing reductions for small phones.
- **≥ 1536 / 1920 / 2560px** — scales up typography and spacing for large monitors/TVs.

---

## ⚠️ The intentional gap (this is the bridge to Project 2)

In `script.js`, both forms **fake** success:

```js
// Contact form — current Project 1 behavior:
submitBtn.textContent = 'Message Sent! ✓';  // shows success...
contactForm.reset();                          // ...but data is DISCARDED
```

There is **no server**, so nothing is actually sent or stored. **Project 2 replaces
this fake behavior with a real `fetch()` call to a FastAPI backend.** Do not delete
this logic in Project 2 — *modify* it (see `04-Project-2-Backend.md`).

### Form fields the backend will receive

**Contact form** (`#contactForm`):
- `name` (text)
- `email` (email, required)
- `message` (textarea)
- `contactType` (radio: `sayHi` | `getQuote`)

**Newsletter form** (footer):
- email input (`#subInput`) + button (`#subBtn`)

---

## ✅ Project 1 acceptance checklist

- [x] Semantic HTML5 landmarks
- [x] Responsive across mobile → 4K
- [x] CSS Grid + Flexbox
- [x] Vanilla JS interactivity (no frameworks)
- [x] Clean, branded, user-friendly UI
- [x] Accessible labels / `aria-*` attributes on nav, forms, controls

---

*Next: `04-Project-2-Backend.md`*
