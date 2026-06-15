---
version: alpha
name: "Agentic Crystalline Light"
description: "Typography baseline relies on Geist for hero headline — largest display text (probe-confirmed h1.text-6xl at 96px)."
colors:
  emerald-signal: "#4ade80"
  linen: "#faf9f7"
  parchment: "#f5f4f0"
  snow: "#ffffff"
  amber-warn: "#b45309"
  cobalt-link: "#2563eb"
  forest-text: "#16a34a"
  graphite-muted: "#737373"
  ink: "#111111"
  violet-pulse: "#7c3aed"
  mist-border: "#e5e5e5"
  void: "#000000"
typography:
  display-xl:
    fontFamily: "Geist"
    fontSize: "96px"
    fontWeight: "300"
    lineHeight: "1"
  display-large:
    fontFamily: "Geist"
    fontSize: "60px"
    fontWeight: "300"
    lineHeight: "63px"
    letterSpacing: "-1.5px"
  display-medium:
    fontFamily: "Geist"
    fontSize: "48px"
    fontWeight: "300"
    lineHeight: "50.4px"
    letterSpacing: "-1.2px"
  heading-2xl:
    fontFamily: "Geist"
    fontSize: "24px"
    fontWeight: "300"
    lineHeight: "32px"
  heading-xl:
    fontFamily: "Geist"
    fontSize: "20px"
    fontWeight: "300"
    lineHeight: "28px"
  body-base:
    fontFamily: "Geist"
    fontSize: "16px"
    fontWeight: "400"
    lineHeight: "24px"
  body-small:
    fontFamily: "Geist"
    fontSize: "14px"
    fontWeight: "400"
    lineHeight: "20px"
    letterSpacing: "0.35px"
  label-caps:
    fontFamily: "Geist"
    fontSize: "11px"
    fontWeight: "400"
    lineHeight: "16.5px"
    letterSpacing: "1.1px"
  label-xs-caps:
    fontFamily: "Geist"
    fontSize: "12px"
    fontWeight: "400"
    lineHeight: "16px"
    letterSpacing: "1.2px"
  code-mono:
    fontFamily: "Geist Mono"
    fontSize: "12px"
    fontWeight: "400"
    lineHeight: "24px"
  code-mono-small:
    fontFamily: "Geist Mono"
    fontSize: "11px"
    fontWeight: "400"
    lineHeight: "17.875px"
  typewriter-label:
    fontFamily: "Courier Prime"
    fontSize: "11px"
    fontWeight: "400"
    lineHeight: "16.5px"
    letterSpacing: "1.1px"
rounded:
  radius-sm: "9px"
  radius-md: "10px"
  radius-button: "14px"
  radius-pill: "16px"
spacing:
  space-1: "4px"
  space-2: "8px"
  space-3: "10px"
  space-4: "12px"
  space-5: "16px"
  space-6: "20px"
  space-7: "24px"
  space-8: "28px"
  space-9: "32px"
  space-10: "40px"
  space-11: "48px"
  space-12: "64px"
  space-13: "80px"
  space-14: "128px"
  space-15: "224px"
---

## Overview

Typography baseline relies on Geist for hero headline — largest display text (probe-confirmed h1.text-6xl at 96px).

This system uses a 4px base grid with scale values 4, 8, 10, 12, 16, 20, 24, 28, 32, 40, 48, 64, 80, 128, 224.

**Signature traits:**
- Core token rhythm: Token evidence indicates consistent color, spacing, and radius rhythm across visible UI.

## Colors

The palette uses 12 validated color tokens across 1 theme profile. Semantic roles stay attached to observed usage so generation agents can choose accents without inventing new color meaning.

**Semantic naming:**
- **action-text** maps to `ink`: Role "text" is grounded by usage context "Primary body text, headings, nav links, button labels — dominant text color across all zones".
- **border-border** maps to `void`: Role "border" is grounded by usage context "Secondary text, footer elements, border overlays".
- **surface-background** maps to `parchment`: Role "background" is grounded by usage context "Navigation bar background (frosted), header surface — high-coverage surface color".
- **content-text** maps to `violet-pulse`: Role "text" is grounded by usage context "Status indicators, code syntax highlights, accent text in footer zone".

### Text Scale
- **Amber Warn** (#b45309): Warning text labels in status/code contexts. Role: text. {authored: rgb(180, 83, 9), space: rgb}
- **Cobalt Link** (#2563eb): Link text, informational accent in footer/content zones. Role: text. {authored: rgb(37, 99, 235), space: rgb}
- **Forest Text** (#16a34a): Success/positive text labels in status contexts. Role: text. {authored: rgb(22, 163, 74), space: rgb}
- **Graphite Muted** (#737373): Muted/secondary text, placeholders. Role: text.
- **Ink** (#111111): Primary body text, headings, nav links, button labels — dominant text color across all zones. Role: text. {authored: rgb(17, 17, 17), space: rgb}
- **Violet Pulse** (#7c3aed): Status indicators, code syntax highlights, accent text in footer zone. Role: text. {authored: rgb(124, 58, 237), space: rgb}

### Interactive
- **Mist Border** (#e5e5e5): Input borders, dividers, card outlines. Role: border.
- **Void** (#000000): Secondary text, footer elements, border overlays. Role: border. {authored: rgba(0, 0, 0, 0.03), space: rgb, alpha: 0.03}

### Surface & Shadows
- **Emerald Signal** (#4ade80): Active/online status glow indicators (green glow shadow), success states. Role: background. {authored: rgb(74, 222, 128), space: rgb}
- **Linen** (#faf9f7): Subtle section background variation, warm off-white surface. Role: background. {authored: rgb(250, 249, 247), space: rgb}
- **Parchment** (#f5f4f0): Navigation bar background (frosted), header surface — high-coverage surface color. Role: background. {authored: rgb(245, 244, 240), space: rgb, alpha: 0.3}
- **Snow** (#ffffff): Card surfaces, popover backgrounds, ring offset. Role: background. {authored: rgb(255, 255, 255), space: rgb, alpha: 0.6}

## Typography

Typography uses Geist, Geist Mono, Courier Prime across extracted hierarchy roles. Keep hierarchy mapped to these token rows before adding decorative type styles.

Mixes Geist and Geist Mono and Courier Prime for visual contrast. Weight range spans light, regular. Sizes range from 11px to 96px.

### Font Roles
- **Headline Font**: Geist
- **Body Font**: Geist

### Type Scale Evidence
| Role | Font | Size | Weight | Line Height | Letter Spacing | Stack / Features | Notes |
|------|------|------|--------|-------------|----------------|------------------|-------|
| Hero headline — largest display text (probe-confirmed h1.text-6xl at 96px) | Geist | 96px | 300 | 1 | normal | Geist, Geist Fallback | Extracted token |
| Section hero headings, large feature titles | Geist | 60px | 300 | 63px | -1.5px | Geist, Geist Fallback | Extracted token |
| Sub-section headings, feature callouts | Geist | 48px | 300 | 50.4px | -1.2px | Geist, Geist Fallback | Extracted token |
| Card headings, section sub-titles | Geist | 24px | 300 | 32px | normal | Geist, Geist Fallback | Extracted token |
| Feature item headings, list titles | Geist | 20px | 300 | 28px | normal | Geist, Geist Fallback | Extracted token |
| Primary body copy, nav links, general UI text — most frequent (419 hits) | Geist | 16px | 400 | 24px | normal | Geist, Geist Fallback | Extracted token |
| Secondary body text, metadata, descriptions | Geist | 14px | 400 | 20px | 0.35px | Geist, Geist Fallback | Extracted token |
| Uppercase micro-labels, category tags, nav button text (probe-confirmed at 11px) | Geist | 11px | 400 | 16.5px | 1.1px | Geist, Geist Fallback | Extracted token |
| Small uppercase labels, stat captions | Geist | 12px | 400 | 16px | 1.2px | Geist, Geist Fallback | Extracted token |
| Inline code, terminal output, agent log snippets | Geist Mono | 12px | 400 | 24px | normal | Geist Mono, Geist Mono Fallback | Extracted token |
| Compact code labels, version strings | Geist Mono | 11px | 400 | 17.875px | normal | Geist Mono, Geist Mono Fallback | Extracted token |
| Decorative typewriter-style labels, retro-tech accents | Courier Prime | 11px | 400 | 16.5px | 1.1px | Courier Prime, monospace | Extracted token |

## Layout

Layout rhythm is inferred from spacing tokens and responsive breakpoint evidence.

### Spacing System
| Token | Value | Px | Notes |
|------|-------|----|-------|
| space-1 | 4px | 4 | Extracted spacing token |
| space-2 | 8px | 8 | Extracted spacing token |
| space-3 | 10px | 10 | Extracted spacing token |
| space-4 | 12px | 12 | Extracted spacing token |
| space-5 | 16px | 16 | Extracted spacing token |
| space-6 | 20px | 20 | Extracted spacing token |
| space-7 | 24px | 24 | Extracted spacing token |
| space-8 | 28px | 28 | Extracted spacing token |
| space-9 | 32px | 32 | Extracted spacing token |
| space-10 | 40px | 40 | Extracted spacing token |
| space-11 | 48px | 48 | Extracted spacing token |
| space-12 | 64px | 64 | Extracted spacing token |
| space-13 | 80px | 80 | Extracted spacing token |
| space-14 | 128px | 128 | Extracted spacing token |
| space-15 | 224px | 224 | Extracted spacing token |

## Elevation & Depth

Keep depth flat unless validated shadow or interaction evidence appears in the extraction payload. Do not invent shadows beyond this evidence boundary.

### Shadow Evidence
| Shadow Token | Layers | Details |
|--------------|--------|---------|
| shadow-nav | 2 | 0px 8px 32px 0px rgba(0, 0, 0, 0.08) |
| shadow-status-glow | 1 | 0px 0px 6px 0px rgb(74, 222, 128) |
| shadow-card-subtle | 1 | 0px 1px 2px 0px rgba(0, 0, 0, 0.03) |
| shadow-card-light | 1 | 0px 1px 3px 0px rgba(0, 0, 0, 0.06) |
| shadow-card-medium | 1 | 0px 1px 3px 0px rgba(0, 0, 0, 0.04) |

### Interaction Signals
| Theme | Signal | Evidence |
|-------|--------|----------|
| Light | backdrop-filter | blur(16px) ; blur(24px) ; blur(12px) |
| Light | outline-color | oklab(0.707999 -0.00000712276 0.0000166297 / 0.5) |
| Light | outline-width | 3px |
| Light | outline-offset | 0px |
| Light | transform | matrix(1, 0, 0, 1, 0, 0) ; matrix(1, 0, 0, 1, 0, 12) ; matrix(1, 0, 0, 1, 0, 28) |

## Shapes

Shape language maps directly to rounded tokens. Keep component corners consistent with the role mapping below before introducing bespoke geometry.

### Radius Roles
| Token | Value | Px | Role Mapping |
|------|-------|----|--------------|
| radius-sm | 9px | 9 | Control corner |
| radius-md | 10px | 10 | Control corner |
| radius-button | 14px | 14 | Card corner |
| radius-pill | 16px | 16 | Card corner |

### Geometry Evidence
| Radius Token | Shape | Units |
|--------------|-------|-------|
| radius-sm | 9px | px |
| radius-md | 10px | px |
| radius-button | 14px | px |
| radius-pill | 16px | px |

## Components

(none detected)

## Do's and Don'ts

Guardrails protect Core token rhythm without adding unsupported visual claims.

| Do | Don't |
|----|---------|
| Do maintain consistent spacing using the base grid | Don't make unsupported claims about absent visual features |
| Do maintain WCAG AA contrast ratios (4.5:1 for normal text) | Don't mix rounded and sharp corners in the same view |
| Do use the primary color only for the single most important action per screen |  |
| Do verify evidence before writing new design-system guidance |  |

## Responsive Evidence

### Breakpoints

No distinct responsive breakpoints were extracted.

## Agent Prompt Guide

### Example Component Prompts
- Create button component using validated primary color role and spacing tokens.
- Create card component with mapped radius role and evidence-backed elevation.
- Create form input component using inferred typography hierarchy and border roles.

### Iteration Guide
1. Start with extracted palette and typography roles only.
2. Map spacing and radius directly from token tables before visual polish.
3. Apply component patterns one section at a time and compare against source intent.
4. Keep elevation claims tied to explicit evidence in output.
5. Iterate with smallest diffs and re-check section hierarchy after each change.
