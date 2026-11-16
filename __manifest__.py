# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    'name': 'POS Prevent Merge',
    'version': '20.0.2.0.0',
    'category': 'Sales/Point of Sale',
    'summary': 'Prevent automatic merging of order lines in POS (Global, by Category, or per Product)',
    'description': """
POS Prevent Merge (Odoo 20)
===========================
Configure your POS register to prevent order lines from being automatically merged:
- Global Mode: Never merge any order lines on the POS terminal.
- Category Mode: Only prevent merging for specific POS Product Categories.
- Product Mode: Prevent merging per individual product via a checkbox on the Product form.
    """,
    'author': 'Odoo Community',
    'website': 'https://www.odoo.com',
    'license': 'LGPL-3',
    'depends': ['point_of_sale'],
    'data': [
        'views/pos_config_views.xml',
        'views/product_views.xml',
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