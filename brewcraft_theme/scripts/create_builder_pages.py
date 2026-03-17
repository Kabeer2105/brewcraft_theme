"""
BrewCraft create_builder_pages.py — Phase 5
Run: bench --site brewcraft.localhost execute brewcraft_theme.scripts.create_builder_pages.run
"""
import frappe
import json
from frappe.exceptions import DuplicateEntryError


# ── Shared helpers ────────────────────────────────────────────────────────────

def section(bg, children):
    return {
        "blockId": frappe.generate_hash(length=8),
        "element": "section",
        "baseStyles": {
            "backgroundColor": bg,
            "padding": "60px 0",
            "width": "100%",
        },
        "children": children,
    }


def container(children):
    return {
        "blockId": frappe.generate_hash(length=8),
        "element": "div",
        "baseStyles": {
            "maxWidth": "1100px",
            "margin": "0 auto",
            "padding": "0 24px",
            "width": "100%",
        },
        "children": children,
    }


def heading(text, level="h1", color="#ffffff", extra=None):
    s = {
        "fontFamily": "'Playfair Display', serif",
        "color": color,
        "marginBottom": "16px",
        "textAlign": "center",
        "fontSize": "h1" == level and "2.8rem" or ("h2" == level and "2rem" or "1.4rem"),
        "fontWeight": "700",
        "lineHeight": "1.2",
    }
    if extra:
        s.update(extra)
    return {
        "blockId": frappe.generate_hash(length=8),
        "element": level,
        "innerHTML": text,
        "baseStyles": s,
    }


def para(text, color="#555555", extra=None):
    s = {
        "color": color,
        "marginBottom": "24px",
        "textAlign": "center",
        "fontSize": "1.1rem",
        "lineHeight": "1.7",
    }
    if extra:
        s.update(extra)
    return {
        "blockId": frappe.generate_hash(length=8),
        "element": "p",
        "innerHTML": text,
        "baseStyles": s,
    }


def btn(text, href, bg="#C8A97A", fg="#2c1a0e"):
    return {
        "blockId": frappe.generate_hash(length=8),
        "element": "a",
        "innerHTML": text,
        "attributes": {"href": href},
        "baseStyles": {
            "display": "inline-block",
            "backgroundColor": bg,
            "color": fg,
            "padding": "14px 28px",
            "borderRadius": "4px",
            "textDecoration": "none",
            "fontWeight": "600",
            "fontSize": "1rem",
            "margin": "8px",
            "fontFamily": "'Inter', sans-serif",
            "cursor": "pointer",
        },
    }


def row(children, gap="24px"):
    return {
        "blockId": frappe.generate_hash(length=8),
        "element": "div",
        "baseStyles": {
            "display": "flex",
            "flexWrap": "wrap",
            "gap": gap,
            "justifyContent": "center",
            "width": "100%",
            "marginTop": "16px",
        },
        "children": children,
    }


def card(title, subtitle, href, bg="#ffffff", width="300px"):
    return {
        "blockId": frappe.generate_hash(length=8),
        "element": "a",
        "attributes": {"href": href},
        "baseStyles": {
            "display": "block",
            "backgroundColor": bg,
            "borderRadius": "8px",
            "padding": "32px 24px",
            "textDecoration": "none",
            "boxShadow": "0 2px 8px rgba(111,78,55,0.12)",
            "width": width,
            "textAlign": "center",
            "border": "1px solid rgba(111,78,55,0.1)",
        },
        "children": [
            {
                "blockId": frappe.generate_hash(length=8),
                "element": "h3",
                "innerHTML": title,
                "baseStyles": {
                    "color": "#6F4E37",
                    "fontFamily": "'Playfair Display', serif",
                    "marginBottom": "8px",
                    "fontSize": "1.3rem",
                    "fontWeight": "700",
                },
            },
            {
                "blockId": frappe.generate_hash(length=8),
                "element": "p",
                "innerHTML": subtitle,
                "baseStyles": {"color": "#7a6050", "fontSize": "0.95rem", "margin": "0"},
            },
        ],
    }


def value_prop(icon, title, subtitle):
    return {
        "blockId": frappe.generate_hash(length=8),
        "element": "div",
        "baseStyles": {
            "textAlign": "center",
            "padding": "24px",
            "width": "260px",
        },
        "children": [
            {
                "blockId": frappe.generate_hash(length=8),
                "element": "div",
                "innerHTML": icon,
                "baseStyles": {"fontSize": "2.5rem", "marginBottom": "12px"},
            },
            {
                "blockId": frappe.generate_hash(length=8),
                "element": "h4",
                "innerHTML": title,
                "baseStyles": {
                    "color": "#6F4E37",
                    "fontFamily": "'Playfair Display', serif",
                    "marginBottom": "8px",
                    "fontSize": "1.1rem",
                    "fontWeight": "700",
                },
            },
            {
                "blockId": frappe.generate_hash(length=8),
                "element": "p",
                "innerHTML": subtitle,
                "baseStyles": {"color": "#7a6050", "fontSize": "0.9rem", "margin": "0"},
            },
        ],
    }


# ── Homepage blocks ───────────────────────────────────────────────────────────

def home_blocks():
    hero = section("#6F4E37", [container([
        heading("Craft Your Perfect Cup", "h1", "#ffffff"),
        para("Premium coffee, tea &amp; brewing gear — delivered to your door", color="#f0e8df"),
        row([
            btn("Shop Coffee", "/coffee-beans", "#C8A97A", "#2c1a0e"),
            btn("Shop Tea", "/teas", "#ffffff", "#6F4E37"),
        ]),
    ])])

    categories = section("#FAF7F2", [container([
        heading("Browse by Category", "h2", "#6F4E37"),
        row([
            card("☕ Coffee Beans", "Single-origin & blends", "/coffee-beans"),
            card("🍵 Teas", "Matcha, Darjeeling & more", "/teas"),
            card("🫖 Brewing Equipment", "Tools for the perfect cup", "/brewing-equipment"),
        ]),
    ])])

    values = section("#ffffff", [container([
        heading("Why BrewCraft", "h2", "#6F4E37"),
        row([
            value_prop("☕", "Single Origin", "Sourced directly from farms worldwide"),
            value_prop("📦", "Free Shipping", "On all orders over $40"),
            value_prop("🌱", "Sustainable", "Ethically sourced, eco-friendly packaging"),
        ]),
    ])])

    cta = section("#C8A97A", [container([
        heading("New to BrewCraft?", "h2", "#2c1a0e"),
        para("Explore our full collection of specialty coffees and teas", color="#5a3a1a"),
        row([btn("View All Products", "/all-products", "#6F4E37", "#ffffff")]),
    ])])

    return [hero, categories, values, cta]


# ── About page blocks ─────────────────────────────────────────────────────────

def about_blocks():
    hero = section("#6F4E37", [container([
        heading("Our Story", "h1", "#ffffff"),
        para("From farm to cup — we are obsessed with quality", color="#f0e8df"),
    ])])

    story = section("#FAF7F2", [container([
        row([
            {
                "blockId": frappe.generate_hash(length=8),
                "element": "div",
                "baseStyles": {"flex": "1", "minWidth": "280px", "padding": "0 16px"},
                "children": [
                    heading("Who We Are", "h2", "#6F4E37", {"textAlign": "left"}),
                    para(
                        "BrewCraft was founded in 2018 in Portland, Oregon, by a small team of obsessive "
                        "coffee and tea lovers who believed that great flavour starts at the source. "
                        "What began as a weekend pop-up at the local farmers' market grew into a full "
                        "roastery and online shop shipping specialty drinks across the United States.",
                        color="#4a3520", extra={"textAlign": "left"},
                    ),
                    para(
                        "Today we work directly with farmers in Ethiopia, Colombia, Guatemala, Japan, "
                        "India, and Morocco — visiting farms, cup-testing every lot, and paying above "
                        "fair-trade prices. We believe you can taste the difference honesty makes.",
                        color="#4a3520", extra={"textAlign": "left"},
                    ),
                ],
            },
            {
                "blockId": frappe.generate_hash(length=8),
                "element": "div",
                "baseStyles": {
                    "flex": "1",
                    "minWidth": "280px",
                    "padding": "32px",
                    "backgroundColor": "#6F4E37",
                    "borderRadius": "8px",
                    "color": "#ffffff",
                    "display": "flex",
                    "alignItems": "center",
                    "justifyContent": "center",
                },
                "children": [
                    {
                        "blockId": frappe.generate_hash(length=8),
                        "element": "blockquote",
                        "innerHTML": (
                            '"Every cup tells a story. We are here to help you find yours."'
                            '<br><br><strong>— BrewCraft Founders</strong>'
                        ),
                        "baseStyles": {
                            "fontFamily": "'Playfair Display', serif",
                            "fontSize": "1.3rem",
                            "lineHeight": "1.8",
                            "color": "#f0e8df",
                            "margin": "0",
                            "fontStyle": "italic",
                        },
                    }
                ],
            },
        ]),
    ])])

    values_section = section("#ffffff", [container([
        heading("What We Stand For", "h2", "#6F4E37"),
        row([
            card("Quality First", "We never compromise on sourcing, roasting, or packaging.", "#"),
            card("Community", "We support farmers, local coffee culture, and our customers.", "#"),
            card("Transparency", "We share exactly where your coffee comes from and why.", "#"),
        ]),
    ])])

    team_section = section("#FAF7F2", [container([
        heading("The BrewCraft Team", "h2", "#6F4E37"),
        row([
            card("Maya Chen", "Head Roaster<br><small>15 years in specialty coffee</small>", "#", bg="#ffffff"),
            card("Diego Morales", "Tea Curator<br><small>Former London tea buyer</small>", "#", bg="#ffffff"),
            card("Sarah Kim", "Customer Experience<br><small>Every order handled with care</small>", "#", bg="#ffffff"),
        ]),
    ])])

    return [hero, story, values_section, team_section]


# ── Upsert helper ─────────────────────────────────────────────────────────────

def upsert_page(page_name, route, title, blocks):
    blocks_json = json.dumps(blocks)
    existing = frappe.db.get_value("Builder Page", {"route": route}, "name")
    if existing:
        doc = frappe.get_doc("Builder Page", existing)
        doc.page_title = title
        doc.blocks = blocks_json
        doc.published = 1
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        print(f"Updated Builder Page: {route}")
    else:
        try:
            doc = frappe.get_doc({
                "doctype": "Builder Page",
                "page_name": page_name,
                "route": route,
                "page_title": title,
                "blocks": blocks_json,
                "published": 1,
            })
            doc.insert(ignore_permissions=True)
            frappe.db.commit()
            print(f"Created Builder Page: {route}")
        except Exception as e:
            print(f"Error creating Builder Page {route}: {e}")
            frappe.db.rollback()


def run():
    print("=== Creating Builder Pages ===")
    upsert_page("home",  "/",      "BrewCraft Home",  home_blocks())
    upsert_page("about", "/about", "About BrewCraft", about_blocks())
    print("=== Builder Pages done ===")
