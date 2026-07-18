---
name: Electro Zone
description: Electronics you can trust, prices you'll love
colors:
  primary: "#28a745"
  primary-hover: "#218838"
  accent-blue: "#007bff"
  accent-blue-hover: "#0056b3"
  neutral-bg: "#fafafa"
  surface: "#ffffff"
  ink: "#333333"
  muted-bg: "#6b7280"
  muted-text: "#6b7280"
  border: "#cccccc"
  overlay: "rgba(0,0,0,0.5)"
  social-facebook: "#3b5998"
typography:
  display:
    fontFamily: "'Segoe UI', system-ui, -apple-system, sans-serif"
    fontSize: "clamp(1.8rem, 5vw, 2.5rem)"
    fontWeight: 700
    lineHeight: 1.2
  body:
    fontFamily: "'Segoe UI', system-ui, -apple-system, sans-serif"
    fontSize: "1rem"
    fontWeight: 400
    lineHeight: 1.6
  label:
    fontFamily: "'Segoe UI', system-ui, -apple-system, sans-serif"
    fontSize: "0.875rem"
    fontWeight: 600
    letterSpacing: "0.025em"
  decorative:
    fontFamily: "'Pacifico', cursive"
    fontSize: "1.25rem"
    fontWeight: 400
rounded:
  sm: "5px"
  md: "8px"
  lg: "10px"
  xl: "16px"
spacing:
  xs: "4px"
  sm: "8px"
  md: "16px"
  lg: "24px"
  xl: "48px"
components:
  button-primary:
    backgroundColor: "{colors.accent-blue}"
    textColor: "#ffffff"
    rounded: "{rounded.sm}"
    padding: "10px 24px"
  button-primary-hover:
    backgroundColor: "{colors.accent-blue-hover}"
  button-feedback:
    backgroundColor: "#4CAF50"
    textColor: "#ffffff"
    rounded: "{rounded.sm}"
    padding: "10px 24px"
  card-service:
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.lg}"
    padding: "{rounded.lg}"
  card-signup:
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.xl}"
  navbar:
    backgroundColor: "{colors.surface}"
    rounded: "0"
  footer:
    backgroundColor: "{colors.muted-bg}"
    textColor: "#ffffff"
---

# Design System: Electro Zone

## 1. Overview

**Creative North Star: "The Trusted Marketplace"**

Electro Zone's visual language is rooted in approachable clarity — a digital marketplace that feels as straightforward and trustworthy as a well-run local electronics shop. The interface uses clean, functional components with restrained layering: enough depth to separate content, never enough to feel heavy or corporate.

The system explicitly rejects cold, impersonal big-box aesthetics. Instead it favors warm neutrals, a confident green anchor, and blue as a reliable action signal. Every screen prioritizes scannability: products breathe, prices are prominent, and the next step is unmistakable.

**Key Characteristics:**
- Clean, functional componentry with subtle shadow depth
- Green as brand identity, blue as action — never competing
- Generous whitespace around products and content
- Warm off-white backgrounds that feel inviting, not sterile
- Typography hierarchy built on weight and size, not decoration

## 2. Colors

A restrained palette anchored by Tech Green as the brand signal, with blue reserved exclusively for interactive elements.

### Primary
- **Tech Green** (#28a745): Brand identity. Used sparingly on section headings (About), hover indicators, and as a trust signal. It carries the brand, not the interface.
- **Tech Green Hover** (#218838): Darkened variant for interactive green states.

### Secondary
- **Action Blue** (#007bff): The color of "do something" — primary buttons, price highlights, clickable links. Blue is the interaction language; green is the brand language. They do not overlap.

### Neutral
- **Off-White Background** (#fafafa): Primary page background. Warm without being cream/parchment. Whiter than `#f5f5f5` but not pure `#ffffff`.
- **Surface White** (#ffffff): Cards, navbar, modals — all lifted containers.
- **Body Ink** (#333333): Primary text. Dark enough for 4.5:1+ contrast against both `#fafafa` and `#ffffff`.
- **Muted Gray** (#6b7280): Footer backgrounds, secondary text, placeholder values. This is the only neutral that pulls cool.
- **Border Light** (#cccccc): Input strokes, dividers, non-interactive outlines.
- **Social Navy** (#3b5998): Facebook brand button; isolated to that context only.

### Named Rules

**The One-Voice Rule.** Tech Green carries the brand; Action Blue carries interaction. A button that is green AND blue for a single action fractures the signal. Pick one: brand moments get green, actionable moments get blue.

## 3. Typography

**Body Font:** Segoe UI, system-ui, -apple-system, sans-serif (the system stack)
**Decorative Font:** Pacifico, cursive (used sparingly in the About section)

**Character:** Clean, readable, and unpretentious. The system stack ensures fast loading and native rendering. No exotic typefaces for headlines — weight and size do the hierarchy work. Pacifico adds one moment of personality on the About page and nowhere else.

### Hierarchy
- **Display** (700, clamp(1.8rem, 5vw, 2.5rem), 1.2): Hero headings and major section titles. Carousel headings use the top end of this scale.
- **Headline** (600, 1.5rem, 1.3): Section sub-headings and card titles.
- **Body** (400, 1rem, 1.6): All running text, product descriptions, form labels. Line length should not exceed 75ch.
- **Label** (600, 0.875rem, 0.025em letter-spacing): Button text, form labels, small captions. Used for scannable metadata.
- **Decorative** (400, 1.25rem): About page quote text in Pacifico. One use, one page.

### Named Rules

**The System-Stack Rule.** No web font imports for body or headings. Segoe UI and the native fallbacks render instantly, match the OS, and avoid layout shift. Pacifico (Google Fonts) is the sole exception, and only on About.

## 4. Elevation

The system uses restrained layering: components sit on the page with subtle shadows that create clean separation without calling attention to themselves. Depth exists to organize, not to decorate.

### Shadow Vocabulary
- **Card Lift** (`box-shadow: 0px 4px 15px rgba(0,0,0,0.1)`): Service cards, signup card. Gentle, diffused hover.
- **Navbar Float** (`box-shadow: 0 2px 5px rgba(0,0,0,0.1)`): Fixed navigation. Just enough to separate from page content.
- **Subtle Card** (`box-shadow: 0px 0px 10px rgba(0,0,0,0.1)`): Subtle containers like the signup form block.

### Named Rules

**The Flat-by-Default Rule.** No shadow on backgrounds or structural containers. Shadows only on interactive or floating elements (cards, navbars, modals). Page sections sit flat on the canvas.

## 5. Components

### Buttons
- **Shape:** Gently rounded (5px default, 6px on signup form)
- **Primary (Blue):** Background #007bff, white text, 10px 24px padding, 5px radius. Hover darkens to #0056b3. Used for main actions: "View Details", "Send", "Post Comment", "Sign Up".
- **Feedback (Green):** Background #4CAF50, white text, 10px padding, 5px radius. Used exclusively for the feedback form submit. Hover darkens to #45a049.
- **Social (Google):** White background, 1px #ccc border, dark text, centered with icon gap.
- **Social (Facebook):** Background #3b5998, white text, centered with icon gap.

### Cards
- **Service Cards:** White background, 10px radius, 4px 15px shadow, hover lift effect (translateY(-5px)). Image fills top with contain-fit, padding inside body.
- **Signup Card:** White background, 16px (rounded-4) radius, heavy shadow (shadow-lg), no border, 24px internal padding.

### Navigation (Navbar)
- Fixed top, full-width, white background, 2px 5px shadow. Items are inline with left logo and right-aligned links. Active link has no special background. Hover adds a green-tinted background (#28a745 at 20% opacity, 5px radius).

### Inputs / Fields
- **Style:** 1px solid #ccc stroke, 5px or 6px radius, 10px internal padding. Clean and minimal.
- **Focus:** Bootstrap default focus ring (blue glow outline).
- **Feedback Form:** Vertical stack layout with 10px gap between fields. Submit button matches full width.

### Carousel
- Full viewport height (minus navbar), images with cover fit. Dark overlay (rgba black at 50%) on captions for text readability. Caption text is centered, white heading at 2.5rem, lighter gray body at 1.2rem. Indicators and prev/next controls use Bootstrap defaults.

### Footer
- Background #6b7280, white text, centered. Social icons are 24px, white, turning link-blue (#0d6efd) on hover. Copyright line sits above.

## 6. Do's and Don'ts

### Do:
- **Do** use Tech Green (#28a745) as a brand accent — section headings, hover highlights, trust signals. Limit its surface area.
- **Do** use Action Blue (#007bff) for everything clickable — buttons, links, prices. Blue means "this does something."
- **Do** keep cards white with gentle shadows. They should feel like product shelves, not floating windows.
- **Do** let products breathe. Generous padding around cards, adequate spacing between grid items.
- **Do** use the system font stack (Segoe UI) everywhere except the About decorative moment.

### Don't:
- **Don't** use green on interactive elements that compete with blue buttons. Green is brand, blue is action.
- **Don't** make the interface cold or corporate — no dark headers, no all-gray everything, no sterile card grids without warmth.
- **Don't** add decorative web fonts for headings. Weight and size do the work; exotic type adds load and fragility.
- **Don't** use shadows on structural containers (page sections, backgrounds). Shadows are for floating elements only.
- **Don't** nest cards or layer multiple shadowed containers inside each other.
- **Don't** use the same button style for primary and social actions — social buttons should visually differentiate (outline or platform color).
