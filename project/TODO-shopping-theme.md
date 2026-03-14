# Shopping Website Theme Plan (Minimal, Clean)

## Information Gathered:

All templates (home, welcome, login, success, add, edit, view) have heavy inline purple gradients/animations. Need unified external CSS.

## Plan:

1. Create static/css/shopping.css: Minimal shopping style (light bg, blue primary, soft shadows, clean forms/cards/buttons).
2. Update all templates: Add CSS link `{{ url_for('static', filename='css/shopping.css') }}`, remove inline <style>, add semantic classes (.container, .card, .form-group, .btn-primary).
3. No app.py changes (per user).

## Dependent Files:

- static/css/shopping.css (new)
- templates/\*.html (7 files: replace inline styles)

## Followup steps:

- Test: `python app.py`, check all pages responsive/clean.
- Serve static in Flask (default ok).

Steps:

- [x] Step 1: Create TODO.
- [x] Step 2: Create static/css/shopping.css with minimal shopping theme (light bg, blue gradients, cards, responsive).
- [x] Step 3: Created base.html for shared layout, will extend in templates.
- [ ] Step 4: Complete.

Progress: Base ready; next template updates.
