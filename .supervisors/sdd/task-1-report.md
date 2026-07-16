# Task 1 Report: base.html — add CDN links, fonts, and Tailwind config

## Status: DONE

## Commits

- `a599d4b` feat: 在 base.html 中添加外部库 CDN 链接和字体

## Verification

- `python manage.py check` passed (0 errors, 0 template issues; only pre-existing CKEditor warning)
- Template renders with all 6 CDN additions:
  1. Google Fonts preconnect (fonts.googleapis.com, fonts.gstatic.com)
  2. Google Fonts stylesheet (Inter + Noto Sans SC)
  3. Animate.css 4.1.1 (cdnjs)
  4. AOS CSS (unpkg)
  5. Tailwind CSS Play CDN with darkMode: 'class' config
  6. AOS JS + initialization script

## Changes Made

**templates/base.html:**
- Added Google Fonts preconnect links before Bootstrap CSS
- Added Google Fonts link, Animate.css, AOS CSS, and Tailwind CDN with config before Custom CSS
- Updated body font-family to use 'Inter', 'Noto Sans SC' (replacing system-only fallback)
- Added AOS JS script tag before Bootstrap JS
- Added AOS initialization script (duration: 800, once: true, offset: 100)
- Updated theme toggle JS: added `classList.toggle('dark', ...)` on both initial load and click handler, alongside existing `setAttribute('data-theme', ...)`, ensuring Tailwind's `dark:` variant and existing CSS `[data-theme="dark"]` selectors both work

## Concerns

- None. All steps from the brief were implemented verbatim, including the pre-flight compatibility fix for Tailwind dark mode.
