"""
BrewCraft seed script — Phase 4
Run: bench --site brewcraft.localhost execute scripts/seed_brewcraft.py
"""
import frappe
from frappe.exceptions import DuplicateEntryError


def run():
    print("=== BrewCraft Seed Script ===")

    # ── Company ──────────────────────────────────────────────────────────────
    if not frappe.db.exists("Company", "BrewCraft Coffee Co."):
        try:
            co = frappe.get_doc({
                "doctype": "Company",
                "company_name": "BrewCraft Coffee Co.",
                "abbr": "BCC",
                "default_currency": "USD",
                "country": "United States",
            })
            co.insert()
            frappe.db.commit()
            print("Created company: BrewCraft Coffee Co.")
        except DuplicateEntryError:
            print("Company already exists, skipping")
        except Exception as e:
            print(f"Error creating company: {e}")
            frappe.db.rollback()
    else:
        print("Company already exists, skipping")

    # ── Warehouse ─────────────────────────────────────────────────────────────
    wh_name = "BrewCraft Store - BCC"
    if not frappe.db.exists("Warehouse", wh_name):
        try:
            wh = frappe.get_doc({
                "doctype": "Warehouse",
                "warehouse_name": "BrewCraft Store",
                "company": "BrewCraft Coffee Co.",
            })
            wh.insert()
            frappe.db.commit()
            print(f"Created warehouse: {wh.name}")
        except DuplicateEntryError:
            print("Warehouse already exists, skipping")
        except Exception as e:
            print(f"Error creating warehouse: {e}")
            frappe.db.rollback()
    else:
        print("Warehouse already exists, skipping")

    # ── Price List ────────────────────────────────────────────────────────────
    if not frappe.db.exists("Price List", "Standard Selling"):
        try:
            pl = frappe.get_doc({
                "doctype": "Price List",
                "price_list_name": "Standard Selling",
                "selling": 1,
                "currency": "USD",
                "enabled": 1,
            })
            pl.insert()
            frappe.db.commit()
            print("Created price list: Standard Selling")
        except DuplicateEntryError:
            print("Price list already exists, skipping")
        except Exception as e:
            print(f"Error creating price list: {e}")
            frappe.db.rollback()
    else:
        # Make sure it's enabled and USD
        pl = frappe.get_doc("Price List", "Standard Selling")
        pl.currency = "USD"
        pl.enabled = 1
        pl.save()
        frappe.db.commit()
        print("Price list Standard Selling already exists, ensured USD + enabled")

    # ── Item Groups ───────────────────────────────────────────────────────────
    groups = ["Coffee Beans", "Teas", "Brewing Equipment"]
    for group in groups:
        if not frappe.db.exists("Item Group", group):
            try:
                ig = frappe.get_doc({
                    "doctype": "Item Group",
                    "item_group_name": group,
                    "parent_item_group": "All Item Groups",
                    "show_in_website": 1,
                    "is_group": 0,
                })
                ig.insert()
                frappe.db.commit()
                print(f"Created item group: {group}")
            except DuplicateEntryError:
                print(f"Item group {group} already exists, skipping")
            except Exception as e:
                print(f"Error creating item group {group}: {e}")
                frappe.db.rollback()
        else:
            print(f"Item group {group} already exists, skipping")

    # ── Products ──────────────────────────────────────────────────────────────
    products = [
        # Coffee Beans
        {
            "item_code": "BEAN-001",
            "item_name": "Ethiopian Yirgacheffe",
            "item_group": "Coffee Beans",
            "price": 24.99,
            "short_description": "Bright and fruity single-origin coffee from the birthplace of Arabica.",
            "description": (
                "<p>Ethiopian Yirgacheffe is widely regarded as one of the world's finest coffees, "
                "grown at high altitudes in the Gedeo Zone of southern Ethiopia — the very birthplace of Arabica coffee. "
                "Our light roast preserves the bean's delicate natural flavors, yielding a cup alive with blueberry and "
                "jasmine aromas, a bright lemony acidity, and a clean, tea-like finish. "
                "Best brewed as pour-over or Chemex to let the floral notes sing. 250g bag.</p>"
            ),
        },
        {
            "item_code": "BEAN-002",
            "item_name": "Colombian Supremo Dark Roast",
            "item_group": "Coffee Beans",
            "price": 19.99,
            "short_description": "Bold and smooth dark roast with chocolate and caramel notes.",
            "description": (
                "<p>Grown in the highlands of Huila, Colombia at over 1,700 metres, our Colombian Supremo "
                "is wet-processed for consistency and dark-roasted to bring out deep notes of dark chocolate, "
                "brown sugar, and walnut. Low acidity makes it a crowd-pleaser for espresso or French press. "
                "A reliable daily driver for anyone who loves a full-bodied, satisfying cup. 250g bag.</p>"
            ),
        },
        {
            "item_code": "BEAN-003",
            "item_name": "House Espresso Blend",
            "item_group": "Coffee Beans",
            "price": 21.99,
            "short_description": "Our signature espresso blend — rich crema, balanced and versatile.",
            "description": (
                "<p>Crafted in our Portland roastery, this signature blend combines 60% Brazilian Cerrado "
                "(natural process, nutty and sweet) with 40% Guatemalan Antigua (washed, bright and balanced). "
                "The result is a medium-dark roast with hazelnut, caramel, and dark cherry notes, a thick crema, "
                "and the versatility to shine as straight espresso or in milk drinks like flat whites and lattes. 250g bag.</p>"
            ),
        },
        # Teas
        {
            "item_code": "TEA-001",
            "item_name": "Japanese Ceremonial Matcha",
            "item_group": "Teas",
            "price": 34.99,
            "short_description": "Stone-ground ceremonial grade matcha from Uji, Japan.",
            "description": (
                "<p>Sourced from century-old tea gardens in Uji, Kyoto — Japan's most revered matcha region — "
                "our Ceremonial Grade matcha is made from first-harvest tencha leaves, shade-grown for 3 weeks "
                "before picking to maximise chlorophyll and L-theanine. Stone-ground to a vivid emerald powder "
                "with a rich umami character, natural sweetness, and zero bitterness when properly whisked. "
                "Unlike culinary grade, it's smooth enough to drink straight in a chawan with hot water (70–80°C). 30g tin.</p>"
            ),
        },
        {
            "item_code": "TEA-002",
            "item_name": "Darjeeling First Flush",
            "item_group": "Teas",
            "price": 27.99,
            "short_description": "The champagne of teas — delicate and floral first flush Darjeeling.",
            "description": (
                "<p>Plucked in March from the misty slopes of the Himalayan foothills in West Bengal, India, "
                "First Flush Darjeeling is the most coveted tea harvest of the year. Our lot comes from a single "
                "estate at 2,000 metres and exhibits the classic muscatel character — a fruity, grape-like quality — "
                "alongside floral notes of white peach and fresh grass. Brew at 90°C for 2–3 minutes; "
                "no milk needed. One of the world's great teas, in season for just 6 weeks. 50g packet.</p>"
            ),
        },
        {
            "item_code": "TEA-003",
            "item_name": "Moroccan Mint Green Tea",
            "item_group": "Teas",
            "price": 14.99,
            "short_description": "Refreshing blend of gunpowder green tea and spearmint leaves.",
            "description": (
                "<p>Inspired by the legendary Moroccan tea ritual, this blend combines Chinese gunpowder green tea "
                "— tightly rolled pellets that unfurl in the cup — with fragrant dried spearmint leaves. "
                "Served sweet and strong in small glasses, it's a symbol of hospitality across North Africa. "
                "Brew at 85°C for 3 minutes; add honey or sugar to taste for the authentic experience. "
                "Moderate caffeine (about 25mg per cup). Refreshing hot or iced. 50g packet.</p>"
            ),
        },
        # Brewing Equipment
        {
            "item_code": "BREW-001",
            "item_name": "Hario V60 Pour-Over Kit",
            "item_group": "Brewing Equipment",
            "price": 44.99,
            "short_description": "The iconic Japanese pour-over dripper — precision brewing at home.",
            "description": (
                "<p>The Hario V60 is the gold standard for pour-over coffee, trusted by specialty coffee shops worldwide. "
                "This kit includes: one heat-resistant borosilicate glass V60 dripper (size 02), 40 tabbed paper filters, "
                "and a stainless steel measuring spoon. The V60's spiral ridges and large single hole allow you to control "
                "flow rate for precise extraction. Produces a clean, bright, filter-style cup. "
                "Works best with a gooseneck kettle and 15–18g of medium-fine ground coffee for a 250ml brew. "
                "Dishwasher safe. Made in Japan.</p>"
            ),
        },
        {
            "item_code": "BREW-002",
            "item_name": "French Press 1L",
            "item_group": "Brewing Equipment",
            "price": 38.99,
            "short_description": "Classic full-immersion brewing for a rich, bold cup.",
            "description": (
                "<p>Our French press uses full-immersion brewing — coffee grounds steep directly in hot water — "
                "for a rich, full-bodied cup with natural oils intact. The 1000ml borosilicate glass carafe "
                "serves 3–4 cups per batch and is scratch-resistant and heat-safe. The stainless steel plunger "
                "with double-layer mesh screen minimises sediment. To brew: add coarsely ground coffee (1:15 ratio), "
                "pour water at 95°C, steep 4 minutes, then press slowly. Rinse with hot water between uses. "
                "Great for bold, chocolatey coffees.</p>"
            ),
        },
        {
            "item_code": "BREW-003",
            "item_name": "Bamboo Matcha Whisk Set",
            "item_group": "Brewing Equipment",
            "price": 29.99,
            "short_description": "Traditional 80-prong chasen with bowl and scoop — complete matcha set.",
            "description": (
                "<p>Everything you need to prepare authentic ceremonial matcha at home. The set includes: "
                "an 80-prong handcrafted bamboo chasen (whisk) for creating a smooth, frothy matcha; "
                "a wide ceramic chawan (matcha bowl) in matte cream with a comfortable hand-feel; "
                "and a bamboo chashaku (scoop) for measuring the perfect 1–2g of matcha powder. "
                "To care for your chasen: pre-soak in warm water before use, rinse after, and air-dry on a kusenaoshi stand. "
                "Never machine wash. Makes a beautiful gift for any tea lover.</p>"
            ),
        },
    ]

    for p in products:
        if not frappe.db.exists("Item", p["item_code"]):
            try:
                item = frappe.get_doc({
                    "doctype": "Item",
                    "item_code": p["item_code"],
                    "item_name": p["item_name"],
                    "item_group": p["item_group"],
                    "stock_uom": "Nos",
                    "is_sales_item": 1,
                    "published_in_website": 1,
                    "show_in_website": 1,
                    "web_long_description": p["description"],
                    "description": p["description"],
                    "website_content": p["description"],
                })
                item.insert()
                frappe.db.commit()
                print(f"Created item: {p['item_code']} — {p['item_name']}")
            except DuplicateEntryError:
                print(f"Item {p['item_code']} already exists, skipping")
            except Exception as e:
                print(f"Error creating item {p['item_code']}: {e}")
                frappe.db.rollback()
                continue
        else:
            print(f"Item {p['item_code']} already exists, skipping")

        # Item Price
        if not frappe.db.exists("Item Price", {"item_code": p["item_code"], "price_list": "Standard Selling"}):
            try:
                ip = frappe.get_doc({
                    "doctype": "Item Price",
                    "item_code": p["item_code"],
                    "price_list": "Standard Selling",
                    "price_list_rate": p["price"],
                    "currency": "USD",
                    "selling": 1,
                })
                ip.insert()
                frappe.db.commit()
                print(f"  Set price ${p['price']} for {p['item_code']}")
            except DuplicateEntryError:
                print(f"  Price for {p['item_code']} already exists, skipping")
            except Exception as e:
                print(f"  Error setting price for {p['item_code']}: {e}")
                frappe.db.rollback()

    # ── Webshop Settings ──────────────────────────────────────────────────────
    try:
        ws = frappe.get_single("Webshop Settings")
        ws.company = "BrewCraft Coffee Co."
        ws.enabled = 1
        ws.show_price = 1
        ws.enable_wishlist = 1
        ws.products_per_page = 9
        ws.save()
        frappe.db.commit()
        print("Webshop Settings updated")
    except Exception as e:
        print(f"Error updating Webshop Settings: {e}")

    print("=== Seed complete ===")


