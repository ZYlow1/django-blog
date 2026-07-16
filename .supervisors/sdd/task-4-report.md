# Task 4 Report: post_list.html — Add AOS Animation Attributes

## Summary

Added AOS (Animate On Scroll) data attributes to `templates/blog/post_list.html` for scroll-triggered animations.

## Changes Made

### File: `templates/blog/post_list.html`

1. **Featured carousel** (line 13): Added `data-aos="fade-up"` to the `<div id="featuredCarousel">` element.

2. **Article cards** (line 78): Added `data-aos="fade-up"` and `data-aos-delay="{% widthratio forloop.counter0 1 100 %}"` to each `<article class="card h-100 fade-in-up">` element. The `widthratio` tag generates delays of 0, 100, 200, etc. based on loop position.

3. **Sidebar widgets** (lines 189, 239, 268, 286, 306): Added `data-aos="fade-left"` with incremental delays:
   - "About me" (line 189): delay 100
   - "Latest comments" (line 239): delay 200
   - "Hot tags" (line 268): delay 300
   - "Archives" (line 286): delay 400
   - "Friends links" (line 306): delay 500

## Verification

- All 6 AOS attributes added correctly (1 carousel + 5 sidebar widgets + 1 article card template with dynamic delay).
- All existing code preserved unchanged.
- Django template syntax verified: `{% widthratio forloop.counter0 1 100 %}` is valid Django template syntax (no filters required for the multiplication).
- Committed as commit `d6a12a4`.

## Files Touched

- `D:\.py项目\django_blog_fixed\django_blog\templates\blog\post_list.html`
