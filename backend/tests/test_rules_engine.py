"""
Unit tests for Legal Metrology Rules Engine
"""

import pytest
from rules_engine import (
    DeclarationField,
    evaluate_legal_metrology_compliance,
    calculate_required_font_height
)


def test_calculate_required_font_height():
    assert calculate_required_font_height(40, is_net_qty_or_mrp=True) == 1.5
    assert calculate_required_font_height(40, is_net_qty_or_mrp=False) == 1.0
    assert calculate_required_font_height(150, is_net_qty_or_mrp=True) == 4.0
    assert calculate_required_font_height(3000, is_net_qty_or_mrp=True) == 10.0


def test_fully_compliant_product():
    fields = {
        "manufacturer_details": DeclarationField(
            field_name="manufacturer_details",
            detected_value="Mfd. by Apex Foods Pvt Ltd, Plot 42, Okhla Ind Area Phase 3, New Delhi - 110020"
        ),
        "country_of_origin": DeclarationField(
            field_name="country_of_origin",
            detected_value="Country of Origin: India"
        ),
        "generic_name": DeclarationField(
            field_name="generic_name",
            detected_value="Whole Wheat Atta / Flour"
        ),
        "net_quantity": DeclarationField(
            field_name="net_quantity",
            detected_value="Net Qty: 5 kg",
            font_height_mm=4.5
        ),
        "mrp": DeclarationField(
            field_name="mrp",
            detected_value="MRP ₹ 260.00 (incl. of all taxes)"
        ),
        "mfg_date": DeclarationField(
            field_name="mfg_date",
            detected_value="Pkd: 05/2024"
        ),
        "unit_sale_price": DeclarationField(
            field_name="unit_sale_price",
            detected_value="₹ 52.00 / kg"
        ),
        "consumer_care": DeclarationField(
            field_name="consumer_care",
            detected_value="Consumer Care Manager, Apex Foods, Tel: 1800-11-2233, Email: care@apexfoods.in"
        )
    }

    result = evaluate_legal_metrology_compliance(fields, pdp_area_sq_cm=150.0)
    assert result.is_compliant is True
    assert result.compliance_score == 100.0
    assert len(result.violations) == 0


def test_non_standard_unit_symbol_violation():
    fields = {
        "manufacturer_details": DeclarationField(
            field_name="manufacturer_details",
            detected_value="Mfd by SoapCorp, Sector 18, Gurugram, Haryana - 122015"
        ),
        "country_of_origin": DeclarationField(
            field_name="country_of_origin",
            detected_value="Made in India"
        ),
        "generic_name": DeclarationField(
            field_name="generic_name",
            detected_value="Bath Soap"
        ),
        "net_quantity": DeclarationField(
            field_name="net_quantity",
            detected_value="Net Wt: 125 gms"  # Non-standard illegal 'gms' symbol!
        ),
        "mrp": DeclarationField(
            field_name="mrp",
            detected_value="MRP Rs 45.00 (incl. of all taxes)"
        ),
        "mfg_date": DeclarationField(
            field_name="mfg_date",
            detected_value="Mfg: 04/2024"
        ),
        "consumer_care": DeclarationField(
            field_name="consumer_care",
            detected_value="Care Exec, Tel: 9876543210, Email: help@soapcorp.com"
        )
    }

    result = evaluate_legal_metrology_compliance(fields, pdp_area_sq_cm=60.0)
    assert result.is_compliant is False
    assert any(v.rule_id == "RULE-6-1-C" for v in result.violations)


def test_missing_mrp_tax_clause_violation():
    fields = {
        "manufacturer_details": DeclarationField(
            field_name="manufacturer_details",
            detected_value="Manufactured by OilRefinery Ltd, GIDC Ankleshwar, Gujarat - 393002"
        ),
        "country_of_origin": DeclarationField(
            field_name="country_of_origin",
            detected_value="Country of Origin: India"
        ),
        "generic_name": DeclarationField(
            field_name="generic_name",
            detected_value="Refined Sunflower Oil"
        ),
        "net_quantity": DeclarationField(
            field_name="net_quantity",
            detected_value="Net Volume: 1 L"
        ),
        "mrp": DeclarationField(
            field_name="mrp",
            detected_value="MRP Rs 140.00"  # Missing mandatory '(incl. of all taxes)' clause!
        ),
        "mfg_date": DeclarationField(
            field_name="mfg_date",
            detected_value="Packed: 03/2024"
        ),
        "consumer_care": DeclarationField(
            field_name="consumer_care",
            detected_value="Care Cell: 1800-44-5566, Email: feedback@oilrefinery.com"
        )
    }

    result = evaluate_legal_metrology_compliance(fields, pdp_area_sq_cm=180.0)
    assert result.is_compliant is False
    assert any(v.rule_id == "RULE-6-1-D" for v in result.violations)
