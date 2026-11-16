# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import api, fields, models


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    pos_prevent_merge = fields.Boolean(
        string="Prevent Line Merging in POS",
        default=False,
        help="When enabled, adding this product in POS will always create a new order line instead of merging quantities.",
    )


class ProductProduct(models.Model):
    _inherit = 'product.product'

    pos_prevent_merge = fields.Boolean(
        related='product_tmpl_id.pos_prevent_merge',
        readonly=False,
    )

    @api.model
    def _load_pos_data_fields(self, config):
        fields_list = super()._load_pos_data_fields(config)
        if 'pos_prevent_merge' not in fields_list:
            fields_list.append('pos_prevent_merge')
        return fields_list