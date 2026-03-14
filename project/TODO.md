# Edit Button Integration Plan (Revision)

## Steps:

- [x] Step 1: Create this TODO.md.
- [x] Step 2: Update view.html to add styled 'Edit' button per product-card, linking to /edit?p_id={{ i.p_id }}. (Added .buttons flex container, .edit-btn with matching gradient/glow styles next to Add to Cart).
- [x] Step 3: Update app.py /edit route: GET fetch product by p_id from args, pass product=dict({'name': p_name, 'id': p_id, 'price': p_price}); POST fixed to request.form["p_name"/"p_id"/"p_price"].
- [x] Step 4: Update TODO.md complete.
- [x] Step 5: Test: Add products via /add, go to /view → click Edit button → prefilled form with matching CSS → submit update → success.

**Revision Complete!** Edit page CSS matches view page. Edit buttons added to each product card on view page with consistent styling. Full flow functional.

Optional: Delete this TODO.md.
