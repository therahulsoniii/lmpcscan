"""
Synthetic Sample Package Generator for Legal Metrology Demonstration
Generates package label images with embedded text, declarations, and bounding box zones.
"""

import os
from PIL import Image, ImageDraw, ImageFont
from typing import Dict, Any, List

SAMPLES_DIR = os.path.join(os.path.dirname(__file__), "samples")


def ensure_samples_dir():
    os.makedirs(SAMPLES_DIR, exist_ok=True)


def draw_label(
    filename: str,
    title: str,
    brand: str,
    category: str,
    declarations: List[tuple],
    bg_color=(252, 252, 252),
    border_color=(30, 41, 59)
) -> str:
    ensure_samples_dir()
    file_path = os.path.join(SAMPLES_DIR, filename)

    img = Image.new("RGB", (700, 900), color=bg_color)
    draw = ImageDraw.Draw(img)

    # Outer packaging border
    draw.rectangle([15, 15, 685, 885], outline=border_color, width=4)
    draw.rectangle([25, 25, 675, 875], outline=(148, 163, 184), width=2)

    # Header banner
    draw.rectangle([25, 25, 675, 120], fill=(15, 23, 42))
    
    try:
        font_title = ImageFont.truetype("arial.ttf", 26)
        font_brand = ImageFont.truetype("arial.ttf", 20)
        font_body = ImageFont.truetype("arial.ttf", 16)
        font_bold = ImageFont.truetype("arialbd.ttf", 16)
    except Exception:
        font_title = font_brand = font_body = font_bold = ImageFont.load_default()

    draw.text((40, 40), brand.upper(), fill=(255, 255, 255), font=font_title)
    draw.text((40, 80), title, fill=(203, 213, 225), font=font_brand)

    # PDP divider line
    draw.line([40, 140, 660, 140], fill=(203, 213, 225), width=2)
    draw.text((40, 150), "MANDATORY DECLARATIONS (LEGAL METROLOGY ACT, 2009)", fill=(71, 85, 105), font=font_bold)

    y = 190
    for label_key, val_text, color in declarations:
        draw.rectangle([35, y - 5, 665, y + 45], outline=(226, 232, 240), fill=(248, 250, 252), width=1)
        draw.text((45, y + 2), f"{label_key}:", fill=(15, 23, 42), font=font_bold)
        draw.text((45, y + 22), val_text, fill=color, font=font_body)
        y += 60

    # Barcode mock
    draw.rectangle([500, 780, 650, 850], fill=(255, 255, 255), outline=(0, 0, 0), width=1)
    for bx in range(510, 640, 4):
        draw.line([bx, 785, bx, 835], fill=(0, 0, 0), width=2)
    draw.text((515, 838), "890123456789", fill=(0, 0, 0), font=font_body)

    img.save(file_path)
    return file_path


def generate_all_samples() -> List[Dict[str, Any]]:
    samples_data = [
        {
            "id": "SAMPLE-001",
            "product_name": "Whole Wheat Atta 5kg",
            "brand": "Apex Harvest",
            "category": "Food & Grains",
            "filename": "sample_001_atta_compliant.png",
            "is_compliant": True,
            "compliance_score": 100.0,
            "pdp_area_sq_cm": 250.0,
            "declarations": {
                "manufacturer_details": {
                    "field_name": "manufacturer_details",
                    "detected_value": "Mfd by Apex Foods Pvt Ltd, Plot 42, Okhla Ind Area Phase 3, New Delhi - 110020",
                    "bounding_box": [22.0, 6.0, 28.0, 95.0]
                },
                "country_of_origin": {
                    "field_name": "country_of_origin",
                    "detected_value": "Country of Origin: India",
                    "bounding_box": [29.0, 6.0, 35.0, 95.0]
                },
                "generic_name": {
                    "field_name": "generic_name",
                    "detected_value": "Whole Wheat Flour / Atta",
                    "bounding_box": [36.0, 6.0, 42.0, 95.0]
                },
                "net_quantity": {
                    "field_name": "net_quantity",
                    "detected_value": "Net Qty: 5 kg",
                    "font_height_mm": 5.0,
                    "bounding_box": [43.0, 6.0, 49.0, 95.0]
                },
                "mrp": {
                    "field_name": "mrp",
                    "detected_value": "MRP ₹ 260.00 (incl. of all taxes)",
                    "bounding_box": [50.0, 6.0, 56.0, 95.0]
                },
                "mfg_date": {
                    "field_name": "mfg_date",
                    "detected_value": "Pkd: 05/2024",
                    "bounding_box": [57.0, 6.0, 63.0, 95.0]
                },
                "unit_sale_price": {
                    "field_name": "unit_sale_price",
                    "detected_value": "USP: ₹ 52.00 / kg",
                    "bounding_box": [64.0, 6.0, 70.0, 95.0]
                },
                "consumer_care": {
                    "field_name": "consumer_care",
                    "detected_value": "Consumer Care Manager, Apex Foods, Tel: 1800-11-2233, Email: care@apexfoods.in",
                    "bounding_box": [71.0, 6.0, 77.0, 95.0]
                }
            },
            "raw_text_render": [
                ("Manufacturer", "Mfd by Apex Foods Pvt Ltd, Plot 42, Okhla Ind Area Phase 3, New Delhi - 110020", (15, 23, 42)),
                ("Country of Origin", "Country of Origin: India", (15, 23, 42)),
                ("Generic Name", "Whole Wheat Flour / Atta", (15, 23, 42)),
                ("Net Quantity", "Net Qty: 5 kg", (16, 185, 129)),
                ("MRP", "MRP ₹ 260.00 (incl. of all taxes)", (16, 185, 129)),
                ("Date of Packing", "Pkd: 05/2024", (15, 23, 42)),
                ("Unit Sale Price", "USP: ₹ 52.00 / kg", (15, 23, 42)),
                ("Consumer Care", "Consumer Care Manager, Apex Foods, Tel: 1800-11-2233, Email: care@apexfoods.in", (15, 23, 42))
            ]
        },
        {
            "id": "SAMPLE-002",
            "product_name": "Herbal Bathing Soap 125g",
            "brand": "Botanica Fresh",
            "category": "Personal Care & Soap",
            "filename": "sample_002_soap_noncompliant.png",
            "is_compliant": False,
            "compliance_score": 56.0,
            "pdp_area_sq_cm": 90.0,
            "declarations": {
                "manufacturer_details": {
                    "field_name": "manufacturer_details",
                    "detected_value": "SoapCorp India, Sector 18, Gurugram, HR - 122015",
                    "bounding_box": [22.0, 6.0, 28.0, 95.0]
                },
                "country_of_origin": {
                    "field_name": "country_of_origin",
                    "detected_value": "Made in India",
                    "bounding_box": [29.0, 6.0, 35.0, 95.0]
                },
                "generic_name": {
                    "field_name": "generic_name",
                    "detected_value": "Toilet Soap",
                    "bounding_box": [36.0, 6.0, 42.0, 95.0]
                },
                "net_quantity": {
                    "field_name": "net_quantity",
                    "detected_value": "Net Wt: 125 gms",  # VIOLATION: Non-standard 'gms' symbol!
                    "font_height_mm": 1.2,  # VIOLATION: Font height too small for 90cm² PDP
                    "bounding_box": [43.0, 6.0, 49.0, 95.0]
                },
                "mrp": {
                    "field_name": "mrp",
                    "detected_value": "MRP Rs 45.00 (incl. of all taxes)",
                    "bounding_box": [50.0, 6.0, 56.0, 95.0]
                },
                "mfg_date": {
                    "field_name": "mfg_date",
                    "detected_value": "Mfg: 04/2024",
                    "bounding_box": [57.0, 6.0, 63.0, 95.0]
                },
                "unit_sale_price": {
                    "field_name": "unit_sale_price",
                    "detected_value": "USP: ₹ 0.36 / g",
                    "bounding_box": [64.0, 6.0, 70.0, 95.0]
                },
                "consumer_care": {
                    "field_name": "consumer_care",
                    "detected_value": "Grievance Manager, Tel: 9876543210",  # VIOLATION: Missing mandatory Email ID!
                    "bounding_box": [71.0, 6.0, 77.0, 95.0]
                }
            },
            "raw_text_render": [
                ("Manufacturer", "SoapCorp India, Sector 18, Gurugram, HR - 122015", (15, 23, 42)),
                ("Country of Origin", "Made in India", (15, 23, 42)),
                ("Generic Name", "Toilet Soap", (15, 23, 42)),
                ("Net Quantity", "Net Wt: 125 gms [VIOLATION: Non-standard 'gms' symbol]", (225, 29, 72)),
                ("MRP", "MRP Rs 45.00 (incl. of all taxes)", (15, 23, 42)),
                ("Mfg Date", "Mfg: 04/2024", (15, 23, 42)),
                ("Unit Sale Price", "USP: ₹ 0.36 / g", (15, 23, 42)),
                ("Consumer Care", "Grievance Manager, Tel: 9876543210 [VIOLATION: Missing Email]", (225, 29, 72))
            ]
        },
        {
            "id": "SAMPLE-003",
            "product_name": "Refined Sunflower Oil 1L",
            "brand": "Golden Glow",
            "category": "Edible Oils",
            "filename": "sample_003_oil_noncompliant.png",
            "is_compliant": False,
            "compliance_score": 64.0,
            "pdp_area_sq_cm": 180.0,
            "declarations": {
                "manufacturer_details": {
                    "field_name": "manufacturer_details",
                    "detected_value": "Mfd by OilRefinery Ltd, GIDC Ankleshwar, Gujarat - 393002",
                    "bounding_box": [22.0, 6.0, 28.0, 95.0]
                },
                "country_of_origin": {
                    "field_name": "country_of_origin",
                    "detected_value": "Country of Origin: India",
                    "bounding_box": [29.0, 6.0, 35.0, 95.0]
                },
                "generic_name": {
                    "field_name": "generic_name",
                    "detected_value": "Refined Sunflower Oil",
                    "bounding_box": [36.0, 6.0, 42.0, 95.0]
                },
                "net_quantity": {
                    "field_name": "net_quantity",
                    "detected_value": "Net Volume: 1 L",
                    "bounding_box": [43.0, 6.0, 49.0, 95.0]
                },
                "mrp": {
                    "field_name": "mrp",
                    "detected_value": "MRP Rs 165.00",  # VIOLATION: Missing mandatory '(incl. of all taxes)' clause!
                    "bounding_box": [50.0, 6.0, 56.0, 95.0]
                },
                "mfg_date": {
                    "field_name": "mfg_date",
                    "detected_value": "Packed: 03/2024",
                    "bounding_box": [57.0, 6.0, 63.0, 95.0]
                },
                "consumer_care": {
                    "field_name": "consumer_care",
                    "detected_value": "Care Cell: 1800-44-5566, Email: feedback@oilrefinery.com",
                    "bounding_box": [64.0, 6.0, 70.0, 95.0]
                }
            },
            "raw_text_render": [
                ("Manufacturer", "Mfd by OilRefinery Ltd, GIDC Ankleshwar, Gujarat - 393002", (15, 23, 42)),
                ("Country of Origin", "Country of Origin: India", (15, 23, 42)),
                ("Generic Name", "Refined Sunflower Oil", (15, 23, 42)),
                ("Net Quantity", "Net Volume: 1 L", (15, 23, 42)),
                ("MRP", "MRP Rs 165.00 [VIOLATION: Missing 'incl. of all taxes']", (225, 29, 72)),
                ("Date of Packing", "Packed: 03/2024", (15, 23, 42)),
                ("Consumer Care", "Care Cell: 1800-44-5566, Email: feedback@oilrefinery.com", (15, 23, 42))
            ]
        },
        {
            "id": "SAMPLE-004",
            "product_name": "Pro Fitness Smartwatch v2",
            "brand": "TechPulse",
            "category": "Electronics & Gadgets",
            "filename": "sample_004_smartwatch_noncompliant.png",
            "is_compliant": False,
            "compliance_score": 44.0,
            "pdp_area_sq_cm": 110.0,
            "declarations": {
                "manufacturer_details": {
                    "field_name": "manufacturer_details",
                    "detected_value": "Imported by TechPulse Pvt Ltd",  # VIOLATION: Missing full street & pincode address!
                    "bounding_box": [22.0, 6.0, 28.0, 95.0]
                },
                "generic_name": {
                    "field_name": "generic_name",
                    "detected_value": "Smartwatch with Heart Rate Monitor",
                    "bounding_box": [29.0, 6.0, 35.0, 95.0]
                },
                "net_quantity": {
                    "field_name": "net_quantity",
                    "detected_value": "Net Qty: 1 N",
                    "bounding_box": [36.0, 6.0, 42.0, 95.0]
                },
                "mrp": {
                    "field_name": "mrp",
                    "detected_value": "MRP ₹ 2,999.00 (incl. of all taxes)",
                    "bounding_box": [43.0, 6.0, 49.0, 95.0]
                },
                "mfg_date": {
                    "field_name": "mfg_date",
                    "detected_value": "Imported: 02/2024",
                    "bounding_box": [50.0, 6.0, 56.0, 95.0]
                }
                # VIOLATION: Missing Country of Origin!
                # VIOLATION: Missing Consumer Care details!
            },
            "raw_text_render": [
                ("Importer Details", "Imported by TechPulse Pvt Ltd [VIOLATION: Incomplete Postal Address]", (225, 29, 72)),
                ("Country of Origin", "NOT DECLARED [VIOLATION: Mandatory Country of Origin missing]", (225, 29, 72)),
                ("Generic Name", "Smartwatch with Heart Rate Monitor", (15, 23, 42)),
                ("Net Quantity", "Net Qty: 1 N", (15, 23, 42)),
                ("MRP", "MRP ₹ 2,999.00 (incl. of all taxes)", (15, 23, 42)),
                ("Date of Import", "Imported: 02/2024", (15, 23, 42)),
                ("Consumer Care", "NOT DECLARED [VIOLATION: Missing Consumer Grievance Details]", (225, 29, 72))
            ]
        }
    ]

    generated_list = []
    for s in samples_data:
        file_path = draw_label(
            filename=s["filename"],
            title=s["product_name"],
            brand=s["brand"],
            category=s["category"],
            declarations=s["raw_text_render"]
        )
        s_data = dict(s)
        s_data["image_path"] = file_path
        generated_list.append(s_data)

    return generated_list


if __name__ == "__main__":
    items = generate_all_samples()
    print(f"Generated {len(items)} sample package packaging images in {SAMPLES_DIR}")
