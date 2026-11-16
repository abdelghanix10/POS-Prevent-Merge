# POS Prevent Merge (Odoo 20)

This **Odoo 20** module prevents automatic merging of order lines in Point of Sale (POS), forcing the POS to create a separate order line each time a product is clicked or scanned.

---

## Features

- **Three Configurable Scopes**:
  1. **All Products**: Never merge any order lines on the POS terminal.
  2. **Specific POS Categories Only**: Only prevent merging for products in selected POS Categories (e.g., *Custom Orders*, *Kitchen Items*), while allowing standard products to merge normally.
  3. **Per-Product Only**: Only prevent merging for products that have **Prevent Line Merging in POS** checked on their Product form.
- **Per-Product Override**: Check **Prevent Line Merging in POS** under the *Point of Sale* tab of any product to ensure it always creates separate order lines.
- **Dual Configuration Access**: Configure from either **Point of Sale → Configuration → Settings** or **Point of Sale → Configuration → Point of Sale**.

---

## Configuration

### Terminal-Level Setup
1. Go to **Point of Sale → Configuration → Settings** (or **Point of Sale → Configuration → Point of Sale**).
2. Enable **Prevent Line Merging**.
3. Choose the **Prevent Merge Scope**:
   - *All Products*
   - *Specific POS Categories Only* (and select the categories)
   - *Products with "Prevent Line Merging" Only*
4. Click **Save**.

### Product-Level Setup
1. Open any product in **Point of Sale → Products → Products**.
2. Go to the **Point of Sale** tab.
3. Enable **Prevent Line Merging in POS** and save.

---

## Technical Details

- **Odoo Version**: `20.0.2.0.0`
- **Module Name**: `pos_prevent_merge`
- **Dependencies**: `point_of_sale`
- **License**: LGPL-3