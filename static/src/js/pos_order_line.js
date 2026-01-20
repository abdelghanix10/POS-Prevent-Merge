/** @odoo-module */

import { PosOrderline } from "@point_of_sale/app/models/pos_order_line";
import { patch } from "@web/core/utils/patch";

/**
 * Patch the PosOrderline model to prevent merging when the
 * POS configuration has prevent_merge enabled.
 */
patch(PosOrderline.prototype, {
    /**
     * Override canBeMergedWith to prevent merging when the POS config
     * has prevent_merge enabled.
     * 
     * @param {Object} orderline - The orderline to potentially merge with
     * @returns {boolean} - Whether the lines can be merged
     */
    canBeMergedWith(orderline) {
        // Check if the POS config has prevent_merge enabled
        if (this.config?.prevent_merge) {
            return false;
        }

        // Call the original method for standard merge logic
        return super.canBeMergedWith(orderline);
    },
});
