# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import fields, models


class PosConfig(models.Model):
    _inherit = 'pos.config'

    prevent_merge = fields.Boolean(
        string="Prevent Line Merging",
        default=False,
        help="If enabled, the POS will create a new order line when adding products "
             "instead of merging with existing lines.",
    )
    prevent_merge_mode = fields.Selection(
        [
            ('all', 'All Products'),
            ('categories', 'Specific POS Categories Only'),
            ('product', 'Products with "Prevent Line Merging" Only'),
        ],
        string="Prevent Merge Scope",
        default='all',
        required=True,
        help="Choose whether to prevent line merging for all products, specific POS categories, or marked products.",
    )
    prevent_merge_pos_categ_ids = fields.Many2many(
        'pos.category',
        'pos_config_prevent_merge_categ_rel',
        'config_id',
        'categ_id',
        string="Prevent Merge Categories",
        help="Products in these POS categories will always create separate order lines.",
    )