"""
BrewCraft configure_webshop.py — Phase 6
Run: bench --site brewcraft.localhost execute scripts/configure_webshop.py
"""
import frappe
from frappe.exceptions import DuplicateEntryError


def run():
    print("=== Configuring Webshop & Website Settings ===")

    # ── Webshop Settings ──────────────────────────────────────────────────────
    try:
        ws = frappe.get_single("Webshop Settings")
        ws.company = "BrewCraft Coffee Co."
        ws.enabled = 1
        ws.show_price = 1
        ws.enable_wishlist = 1
        ws.products_per_page = 9
        ws.home_page = "home"
        if hasattr(ws, "enable_field_filters"):
            ws.enable_field_filters = 1
        ws.save()
        frappe.db.commit()
        print("Webshop Settings saved")
    except Exception as e:
        print(f"Error updating Webshop Settings: {e}")

    # ── Website Settings ──────────────────────────────────────────────────────
    try:
        site = frappe.get_single("Website Settings")
        site.home_page = "home"
        site.copyright = "© 2025 BrewCraft Coffee Co. All rights reserved."

        if hasattr(site, "top_bar_color"):
            site.top_bar_color = "#6F4E37"
        if hasattr(site, "website_theme_color"):
            site.website_theme_color = "#6F4E37"
        if hasattr(site, "footer_logo"):
            site.footer_logo = None

        # Clear and rebuild top bar items
        site.top_bar_items = []
        nav_items = [
            {"label": "Coffee Beans", "url": "/all-products?item_group=Coffee+Beans"},
            {"label": "Teas",         "url": "/all-products?item_group=Teas"},
            {"label": "Equipment",    "url": "/all-products?item_group=Brewing+Equipment"},
            {"label": "About",        "url": "/about"},
        ]
        for nav in nav_items:
            site.append("top_bar_items", {
                "label": nav["label"],
                "url":   nav["url"],
                "right": 0,
            })

        site.save()
        frappe.db.commit()
        print("Website Settings saved")
        print(f"  Navbar items: {[n['label'] for n in nav_items]}")
    except Exception as e:
        print(f"Error updating Website Settings: {e}")

    print("=== Configuration complete ===")


