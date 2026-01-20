# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import fields, models


class PosConfig(models.Model):
    _inherit = 'pos.config'

    prevent_merge = fields.Boolean(
        string="Prevent Line Merging",
        default=False,
        help="If enabled, the POS will always create a new order line when adding products "
             "instead of merging with existing lines of the same product."
    )
