# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    'name': 'POS Prevent Merge',
    'version': '19.0.1.0.0',
    'category': 'Sales/Point of Sale',
    'summary': 'Prevent automatic merging of order lines in POS',
    'description': """
POS Prevent Merge
=================
This module allows you to configure a POS register to prevent order lines from being
automatically merged.

When enabled on a POS configuration, every time a cashier scans or clicks a product,
it will always create a new order line instead of incrementing the quantity
of an existing line.

Configuration:
- Go to Point of Sale > Configuration > Point of Sale
- Enable "Prevent Line Merging" option
    """,
    'author': 'Odoo Community',
    'website': 'https://www.odoo.com',
    'license': 'LGPL-3',
    'depends': ['point_of_sale'],
    'data': [
        'views/pos_config_views.xml',
    ],
    'assets': {
        'point_of_sale._assets_pos': [
            'pos_prevent_merge/static/src/js/pos_order_line.js',
        ],
    },
    'installable': True,
    'auto_install': False,
    'application': False,
}
