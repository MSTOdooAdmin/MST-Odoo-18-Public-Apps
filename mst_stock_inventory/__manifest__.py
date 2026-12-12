{
    "name": "MST Stock Inventory Adjustment",
    "version": "18.0.1.0.0",
    "category": "Inventory/Inventory",
    "summary": "Group inventory adjustments into one document with a Draft / In Progress / Done workflow.",
    "description": """
        MST Stock Inventory Adjustment
        ==============================

        This module adds an "Inventory Adjustment" document so stock counts can be planned,
        tracked and closed as one group instead of line by line.

        Key Features
        ------------
        - Create an Inventory Adjustment for All Products, Manual Selection, Product Category,
          One Product or a Lot/Serial Number.
        - Select one or more locations, with the option to exclude sublocations.
        - "Start Adjustment" loads the matching quants and marks them as To Do.
        - Blocks overlapping adjustments on the same location or product while one is in progress.
        - Tracks the stock move lines created by each adjustment.
        - Assign a responsible user and an owner to each adjustment.
        - Optional setting "Auto Complete Inventory Adjustment" (Inventory > Configuration > Settings):
          the adjustment is set to Done automatically once all its quants are applied.

        Use Case
        --------
        Ideal for periodic or cycle counts where a warehouse team needs to count a defined set
        of products/locations and close the count as a single, traceable operation.

        Notes
        -----
        - Menu: Inventory > Operations > Adjustments > Inventory Adjustments.
          The standard "Physical Inventory" menu remains available.
        - Multi-company compatible (record rule per company).
        - Adjustments can only be deleted in Draft state.
        - Based on the OCA module stock_inventory (ForgeFlow, LGPL-3).

        Support
        -------
        For customizations or enhancements, contact the Mind Spark Technologies.

        """,
    "author": "MindSpark Technologies",
    "maintainer": "MindSpark Technologies",
    "website": "https://mindsparktechnologies.com/odoo/",
    "license": "LGPL-3",
    "depends": ["stock"],
    "data": [
        "security/ir.model.access.csv",
        "security/security.xml",
        "views/stock_inventory.xml",
        "views/stock_quant.xml",
        "views/stock_move_line.xml",
        "views/res_config_settings_view.xml",
    ],
    "images": [
        "static/description/banner.png",
    ],
    "installable": True,
    "application": False,
    "auto_install": False,
}
