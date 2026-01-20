# POS Prevent Merge

Odoo 19 module to prevent automatic merging of order lines in Point of Sale.

## Overview

By default, Odoo POS automatically merges order lines when the same product is added multiple times. This module adds a configuration option to disable this behavior, forcing the POS to create a new order line each time a product is added.

## Features

- **Global POS Setting**: Configure the merge prevention at the POS register level
- **Simple Toggle**: Easy-to-use checkbox in POS configuration
- **No Product Changes**: Works globally without modifying individual products

## Installation

1. Copy the `pos_prevent_merge` folder to your Odoo addons directory
2. Restart the Odoo server
3. Go to **Apps** → Update Apps List
4. Search for "POS Prevent Merge" and click **Install**

## Configuration

1. Go to **Point of Sale** → **Configuration** → **Point of Sale**
2. Select your POS configuration
3. Enable **"Prevent Line Merging"** checkbox
4. Save

## Usage

Once enabled, every time a cashier:
- Scans a product barcode
- Clicks on a product in the POS interface

A **new order line** will be created instead of incrementing the quantity on an existing line.

## Use Cases

This feature is useful for:
- Products that require individual notes per item
- Businesses that need to track each item separately
- Special pricing scenarios where each item needs individual handling
- Serial number tracking where items shouldn't be grouped

## Technical Details

### Module Structure

```
pos_prevent_merge/
├── __init__.py
├── __manifest__.py
├── .gitignore
├── README.md
├── models/
│   ├── __init__.py
│   └── pos_config.py
├── static/
│   └── src/
│       └── js/
│           └── pos_order_line.js
└── views/
    └── pos_config_views.xml
```

### Dependencies

- `point_of_sale`

### Compatibility

- Odoo 19.0

## License

LGPL-3

## Author

Odoo Community

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
