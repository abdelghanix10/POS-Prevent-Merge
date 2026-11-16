/** @odoo-module */

import { PosOrderline } from "@point_of_sale/app/models/pos_order_line";
import { patch } from "@web/core/utils/patch";

/**
 * Patch PosOrderline to prevent merging based on POS configuration
 * (All products, specific POS categories, or per-product setting).
 */
patch(PosOrderline.prototype, {
  _shouldPreventLineMerge(orderline) {
    const product = this.product_id || orderline?.product_id;

    // 1. Always respect per-product "Prevent Line Merging in POS" flag if set
    if (product?.pos_prevent_merge) {
      return true;
    }

    // 2. Check POS Configuration settings
    const config =
      this.config ||
      this.order_id?.config ||
      this.order_id?.config_id ||
      orderline?.config ||
      this.models?.["pos.config"]?.getFirst?.();

    if (!config?.prevent_merge) {
      return false;
    }

    const mode = config.prevent_merge_mode || "all";

    if (mode === "all") {
      return true;
    }

    if (mode === "categories") {
      const rawAllowedCategs = config.prevent_merge_pos_categ_ids || [];
      const blockedCategIds = new Set(
        (Array.isArray(rawAllowedCategs)
          ? rawAllowedCategs
          : [...rawAllowedCategs]
        ).map((c) => (c && typeof c === "object" ? c.id : c)),
      );
      if (blockedCategIds.size === 0 || !product) {
        return false;
      }

      const prodCategs = product.pos_categ_ids || [];
      const prodCategArray = Array.isArray(prodCategs)
        ? prodCategs
        : [...prodCategs];
      return prodCategArray.some((c) => {
        const cId = c && typeof c === "object" ? c.id : c;
        return blockedCategIds.has(cId);
      });
    }

    // mode === 'product' is already handled by step 1 (`product?.pos_prevent_merge`)
    return false;
  },

  canBeMergedWith(orderline) {
    if (this._shouldPreventLineMerge(orderline)) {
      return false;
    }
    return super.canBeMergedWith(orderline);
  },
});
