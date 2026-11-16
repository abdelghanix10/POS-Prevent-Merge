# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    pos_prevent_merge = fields.Boolean(
        related='pos_config_id.prevent_merge',
        readonly=False,
    )
    pos_prevent_merge_mode = fields.Selection(
        related='pos_config_id.prevent_merge_mode',
        readonly=False,
    )
    pos_prevent_merge_pos_categ_ids = fields.Many2many(
        related='pos_config_id.prevent_merge_pos_categ_ids',
        readonly=False,
    )