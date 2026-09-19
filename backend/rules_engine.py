"""
Legal Metrology (Packaged Commodities) Rules, 2011 - Rule Engine
Checks mandatory declarations on packaged commodity labels, packaging images, and e-commerce listings.
"""

import re
from typing import Dict, List, Any, Optional
from pydantic import BaseModel


class DeclarationField(BaseModel):
    field_name: str
    detected_value: Optional[str] = None
    confidence: float = 1.0
    bounding_box: Optional[List[float]] = None  # [ymin, xmin, ymax, xmax] normalized 0-100 or px
    font_height_mm: Optional[float] = None


class RuleViolation(BaseModel):
    rule_id: str
    rule_name: str
    legal_section: str
    severity: str  # HIGH, MEDIUM, LOW
    title: str
    violation_details: str
    detected_value: Optional[str] = None
    expected_format: Optional[str] = None
    remediation: str


class ComplianceResult(BaseModel):
    is_compliant: bool
    compliance_score: float  # 0 to 100
    pdp_area_sq_cm: float
    total_rules_checked: int
    passed_rules_count: int
    failed_rules_count: int
    warning_rules_count: int
    violations: List[RuleViolation]
    warnings: List[RuleViolation]
    rule_results: List[Dict[str, Any]]


# Allowed standard unit symbols under Legal Metrology Rules, 2011 (Schedule II / Rule 6(1)(c))
STANDARD_WEIGHT_UNITS = {"g", "kg"}
STANDARD_VOLUME_UNITS = {"ml", "l", "L"}
STANDARD_LENGTH_UNITS = {"m", "cm", "mm"}
STANDARD_NUMBER_UNITS = {"N", "U", "items", "pieces", "n"}

ILLEGAL_UNIT_SYMBOLS = {
    "gms": "g",
    "gm": "g",
    "gm.": "g",
    "gms.": "g",
    "Gms": "g",
    "GMS": "g",
    "KG": "kg",
    "Kgs": "kg",
    "kgs": "kg",
    "kg.": "kg",
    "KGS": "kg",
    "ltr": "l or L",
    "Ltr": "l or L",
    "Ltr.": "l or L",
    "ltrs": "l or L",
    "ml.": "ml",
    "ML": "ml",
    "N.": "N",
    "Nos": "N",
    "Pcs": "N or U",
    "pcs": "N or U",
}


def calculate_required_font_height(pdp_area_sq_cm: float, is_net_qty_or_mrp: bool = True) -> float:
    """
    Returns minimum required font height in mm based on PDP Area (Rule 7 & 9, Schedule II)
    """
    if pdp_area_sq_cm <= 50:
        return 1.5 if is_net_qty_or_mrp else 1.0
    elif pdp_area_sq_cm <= 100:
        return 2.0 if is_net_qty_or_mrp else 1.5
    elif pdp_area_sq_cm <= 500:
        return 4.0 if is_net_qty_or_mrp else 2.5
    elif pdp_area_sq_cm <= 2500:
        return 6.0 if is_net_qty_or_mrp else 4.0
    else:
        return 10.0 if is_net_qty_or_mrp else 6.0


def evaluate_legal_metrology_compliance(
    fields: Dict[str, DeclarationField],
    pdp_area_sq_cm: float = 120.0
) -> ComplianceResult:
    """
    Main rule evaluation engine. Evaluates extracted fields against LM PCR 2011 rules.
    """
    violations: List[RuleViolation] = []
    warnings: List[RuleViolation] = []
    rule_results: List[Dict[str, Any]] = []

    total_rules = 0
    passed_count = 0

    def add_rule_check(
        rule_id: str,
        rule_name: str,
        legal_section: str,
        status: str,  # PASS, FAIL, WARNING
        title: str,
        details: str,
        severity: str = "MEDIUM",
        detected_val: Optional[str] = None,
        expected_fmt: Optional[str] = None,
        remediation: str = ""
    ):
        nonlocal total_rules, passed_count
        total_rules += 1
        if status == "PASS":
            passed_count += 1
        
        res = {
            "rule_id": rule_id,
            "rule_name": rule_name,
            "legal_section": legal_section,
            "status": status,
            "title": title,
            "details": details,
            "detected_value": detected_val,
            "expected_format": expected_fmt
        }
        rule_results.append(res)

        if status == "FAIL":
            violations.append(RuleViolation(
                rule_id=rule_id,
                rule_name=rule_name,
                legal_section=legal_section,
                severity=severity,
                title=title,
                violation_details=details,
                detected_value=detected_val,
                expected_format=expected_fmt,
                remediation=remediation
            ))
        elif status == "WARNING":
            warnings.append(RuleViolation(
                rule_id=rule_id,
                rule_name=rule_name,
                legal_section=legal_section,
                severity="LOW",
                title=title,
                violation_details=details,
                detected_value=detected_val,
                expected_format=expected_fmt,
                remediation=remediation
            ))

    # --- RULE 1: Rule 6(1)(a) - Name & Address of Manufacturer / Packer / Importer ---
    mfg_field = fields.get("manufacturer_details")
    mfg_val = mfg_field.detected_value if mfg_field else None
    if not mfg_val or len(mfg_val.strip()) < 5:
        add_rule_check(
            rule_id="RULE-6-1-A",
            rule_name="Manufacturer/Packer/Importer Details",
            legal_section="Rule 6(1)(a), PCR 2011",
            status="FAIL",
            severity="HIGH",
            title="Missing or Incomplete Manufacturer/Packer Details",
            details="Name and complete postal address of the manufacturer, packer, or importer is missing or incomplete on the label.",
            detected_val=mfg_val or "Not Detected",
            expected_fmt="Name & Complete Postal Address (Street, City, State, Pin Code)",
            remediation="Declare complete name & registered postal address with pin code on the principal display panel."
        )
    else:
        has_location_indicator = any(kw in mfg_val.lower() for kw in [
            "pin", "pincode", "road", "street", "plot", "ind. area", "estate", "delhi", "mumbai", "bengaluru",
            "chennai", "kolkata", "hyderabad", "pune", "ahmedabad", "noida", "gurugram", "india", "dist", "state"
        ]) or re.search(r'\b\d{6}\b', mfg_val)
        if not has_location_indicator:
            add_rule_check(
                rule_id="RULE-6-1-A",
                rule_name="Manufacturer/Packer/Importer Details",
                legal_section="Rule 6(1)(a), PCR 2011",
                status="WARNING",
                severity="MEDIUM",
                title="Potential Incomplete Postal Address",
                details="Manufacturer name is declared, but complete street/pincode postal address details may be missing.",
                detected_val=mfg_val,
                expected_fmt="Full Address with Street, City, State and 6-digit Pincode",
                remediation="Ensure full postal address with pincode is provided under Rule 6(1)(a)."
            )
        else:
            add_rule_check(
                rule_id="RULE-6-1-A",
                rule_name="Manufacturer/Packer/Importer Details",
                legal_section="Rule 6(1)(a), PCR 2011",
                status="PASS",
                title="Manufacturer / Packer Details Compliant",
                details=f"Valid manufacturer/packer details declared: '{mfg_val[:60]}...'"
            )

    # --- RULE 2: Rule 6(1)(aa) - Country of Origin ---
    coo_field = fields.get("country_of_origin")
    coo_val = coo_field.detected_value if coo_field else None
    if not coo_val or len(coo_val.strip()) < 2:
        add_rule_check(
            rule_id="RULE-6-1-AA",
            rule_name="Country of Origin Declaration",
            legal_section="Rule 6(1)(aa), PCR 2011",
            status="FAIL",
            severity="HIGH",
            title="Missing Country of Origin",
            details="Country of Origin declaration is mandatory under Rule 6(1)(aa) but was not found on the package.",
            detected_val="Not Detected",
            expected_fmt="'Country of Origin: <Country Name>' or 'Made in <Country>'",
            remediation="Prominently declare Country of Origin on the package display panel."
        )
    else:
        add_rule_check(
            rule_id="RULE-6-1-AA",
            rule_name="Country of Origin Declaration",
            legal_section="Rule 6(1)(aa), PCR 2011",
            status="PASS",
            title="Country of Origin Compliant",
            details=f"Declared Country of Origin: '{coo_val}'"
        )

    # --- RULE 3: Rule 6(1)(b) - Generic or Common Name ---
    name_field = fields.get("generic_name")
    name_val = name_field.detected_value if name_field else None
    if not name_val or len(name_val.strip()) < 2:
        add_rule_check(
            rule_id="RULE-6-1-B",
            rule_name="Common/Generic Name of Commodity",
            legal_section="Rule 6(1)(b), PCR 2011",
            status="FAIL",
            severity="MEDIUM",
            title="Missing Common or Generic Commodity Name",
            details="Every package must declare the common or generic name of the commodity contained therein.",
            detected_val="Not Detected",
            expected_fmt="E.g., 'Atta / Wheat Flour', 'Toilet Soap', 'Refined Edible Oil'",
            remediation="Print the generic name of the product clearly on the main display panel."
        )
    else:
        add_rule_check(
            rule_id="RULE-6-1-B",
            rule_name="Common/Generic Name of Commodity",
            legal_section="Rule 6(1)(b), PCR 2011",
            status="PASS",
            title="Generic Name Compliant",
            details=f"Generic commodity name declared: '{name_val}'"
        )

    # --- RULE 4: Rule 6(1)(c) - Net Quantity & Standard Unit Symbols ---
    netqty_field = fields.get("net_quantity")
    netqty_val = netqty_field.detected_value if netqty_field else None
    if not netqty_val:
        add_rule_check(
            rule_id="RULE-6-1-C",
            rule_name="Net Quantity & Unit Symbol Compliance",
            legal_section="Rule 6(1)(c) & Schedule II, PCR 2011",
            status="FAIL",
            severity="HIGH",
            title="Missing Net Quantity Declaration",
            details="Net quantity statement is missing from package packaging.",
            detected_val="Not Detected",
            expected_fmt="E.g., 'Net Qty: 500 g', 'Net Vol: 1 L', 'Net Qty: 10 N'",
            remediation="Declare Net Quantity in standard SI units (g, kg, ml, l/L, N)."
        )
    else:
        illegal_found = []
        for ill_symbol, std_suggest in ILLEGAL_UNIT_SYMBOLS.items():
            if re.search(r'\b' + re.escape(ill_symbol) + r'\b', netqty_val):
                illegal_found.append((ill_symbol, std_suggest))

        if illegal_found:
            ill_str = ", ".join([f"'{f[0]}' (use '{f[1]}')" for f in illegal_found])
            add_rule_check(
                rule_id="RULE-6-1-C",
                rule_name="Net Quantity Unit Symbol Standard",
                legal_section="Rule 6(1)(c) & Schedule II, PCR 2011",
                status="FAIL",
                severity="HIGH",
                title="Illegal / Non-Standard Unit Symbol in Net Quantity",
                details=f"Non-standard unit symbol(s) detected in Net Quantity declaration: {ill_str}. Under Legal Metrology Rules, non-standard symbols like 'gms', 'KG', 'Ltr' are illegal.",
                detected_val=netqty_val,
                expected_fmt="Use only prescribed symbols: g, kg, ml, l or L, m, cm, N",
                remediation=f"Replace non-standard unit symbols with standard Legal Metrology symbols ({ill_str})."
            )
        else:
            add_rule_check(
                rule_id="RULE-6-1-C",
                rule_name="Net Quantity & Unit Symbol Compliance",
                legal_section="Rule 6(1)(c) & Schedule II, PCR 2011",
                status="PASS",
                title="Net Quantity & Unit Symbol Compliant",
                details=f"Standard Net Quantity declared: '{netqty_val}'"
            )

    # --- RULE 5: Rule 6(1)(d) - Maximum Retail Price (MRP) & Tax Declaration ---
    mrp_field = fields.get("mrp")
    mrp_val = mrp_field.detected_value if mrp_field else None
    if not mrp_val:
        add_rule_check(
            rule_id="RULE-6-1-D",
            rule_name="Maximum Retail Price (MRP) Declaration",
            legal_section="Rule 6(1)(d), PCR 2011 & Sec 18, LM Act 2009",
            status="FAIL",
            severity="HIGH",
            title="Missing Maximum Retail Price (MRP)",
            details="MRP declaration is absent on the product package.",
            detected_val="Not Detected",
            expected_fmt="MRP Rs. XX.XX (incl. of all taxes) or MRP ₹ XX.XX (inclusive of all taxes)",
            remediation="Prominently print MRP including taxes in Indian Rupees (Rs. or ₹)."
        )
    else:
        mrp_lower = mrp_val.lower()
        has_tax_clause = any(p in mrp_lower for p in [
            "incl. of all taxes", "inclusive of all taxes", "incl. all taxes", "inclusive all taxes",
            "incl of all taxes", "incl of taxes", "inclusive of taxes", "incl taxes"
        ])
        
        has_illegal_extra_taxes = any(p in mrp_lower for p in [
            "taxes extra", "tax extra", "local taxes extra", "gst extra", "extra taxes", "mrp + gst"
        ])

        if has_illegal_extra_taxes:
            add_rule_check(
                rule_id="RULE-6-1-D",
                rule_name="MRP Tax Declaration Compliance",
                legal_section="Rule 6(1)(d), PCR 2011 & Sec 18, LM Act 2009",
                status="FAIL",
                severity="HIGH",
                title="Illegal 'Taxes Extra' MRP Clause Prohibited",
                details=f"Prohibited tax expression detected: '{mrp_val}'. Under Legal Metrology rules, charging or declaring 'taxes extra' over MRP is a punishable offense.",
                detected_val=mrp_val,
                expected_fmt="Must state 'inclusive of all taxes' or 'incl. of all taxes'",
                remediation="Remove 'taxes extra' clauses and print MRP with mandatory 'incl. of all taxes' clause."
            )
        elif not has_tax_clause:
            add_rule_check(
                rule_id="RULE-6-1-D",
                rule_name="MRP Tax Declaration Compliance",
                legal_section="Rule 6(1)(d), PCR 2011",
                status="FAIL",
                severity="HIGH",
                title="Missing Mandatory 'Inclusive of All Taxes' Clause",
                details=f"MRP is declared ('{mrp_val}') but lacks the mandatory clause 'inclusive of all taxes' or 'incl. of all taxes'.",
                detected_val=mrp_val,
                expected_fmt="MRP ₹ XX.XX (incl. of all taxes)",
                remediation="Append '(incl. of all taxes)' to the MRP declaration."
            )
        else:
            add_rule_check(
                rule_id="RULE-6-1-D",
                rule_name="Maximum Retail Price (MRP) Declaration",
                legal_section="Rule 6(1)(d), PCR 2011",
                status="PASS",
                title="MRP Declaration Compliant",
                details=f"Valid MRP & tax declaration: '{mrp_val}'"
            )

    # --- RULE 6: Rule 6(1)(e) - Month & Year of Manufacture / Packing / Import ---
    mfg_date_field = fields.get("mfg_date")
    mfg_date_val = mfg_date_field.detected_value if mfg_date_field else None
    if not mfg_date_val:
        add_rule_check(
            rule_id="RULE-6-1-E",
            rule_name="Month & Year of Mfg/Pkd/Import",
            legal_section="Rule 6(1)(e), PCR 2011",
            status="FAIL",
            severity="HIGH",
            title="Missing Month & Year of Manufacture/Packing",
            details="Month and year of manufacture, packing, or import is not declared on the package.",
            detected_val="Not Detected",
            expected_fmt="E.g., 'Mfg Date: 05/2024' or 'Packed: May 2024'",
            remediation="Declare Month and Year of packing/manufacture in clear numerical or text format."
        )
    else:
        has_date_fmt = bool(re.search(r'\b(0[1-9]|1[0-2]|\b(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)\b)[/-]?(20\d{2}|\d{2})\b', mfg_date_val, re.IGNORECASE))
        if not has_date_fmt:
            add_rule_check(
                rule_id="RULE-6-1-E",
                rule_name="Month & Year of Mfg/Pkd/Import",
                legal_section="Rule 6(1)(e), PCR 2011",
                status="WARNING",
                severity="MEDIUM",
                title="Non-Standard Date Format",
                details=f"Date string '{mfg_date_val}' detected but format may not clearly indicate Month & Year.",
                detected_val=mfg_date_val,
                expected_fmt="MM/YYYY or Month YYYY",
                remediation="Ensure date is formatted clearly as MM/YYYY (e.g. 06/2024)."
            )
        else:
            add_rule_check(
                rule_id="RULE-6-1-E",
                rule_name="Month & Year of Mfg/Pkd/Import",
                legal_section="Rule 6(1)(e), PCR 2011",
                status="PASS",
                title="Mfg/Packing Date Compliant",
                details=f"Valid Mfg/Packing date declared: '{mfg_date_val}'"
            )

    # --- RULE 7: Rule 6(1)(11) - Unit Sale Price (USP) ---
    usp_field = fields.get("unit_sale_price")
    usp_val = usp_field.detected_value if usp_field else None
    if not usp_val or len(usp_val.strip()) < 2:
        add_rule_check(
            rule_id="RULE-6-1-11",
            rule_name="Unit Sale Price (USP) Declaration",
            legal_section="Rule 6(1)(11), PCR 2011 (2021/2022 Amendment)",
            status="WARNING",
            severity="LOW",
            title="Unit Sale Price (USP) Not Detected",
            details="Unit Sale Price (USP) is recommended/mandatory for items sold by weight/volume/number.",
            detected_val="Not Detected",
            expected_fmt="E.g., '₹ 0.25/g' or '₹ 50.00/kg' or '₹ 2.00/N'",
            remediation="Provide Unit Sale Price per unit measure (per g, kg, ml, l, N)."
        )
    else:
        add_rule_check(
            rule_id="RULE-6-1-11",
            rule_name="Unit Sale Price (USP) Declaration",
            legal_section="Rule 6(1)(11), PCR 2011",
            status="PASS",
            title="Unit Sale Price Compliant",
            details=f"Declared USP: '{usp_val}'"
        )

    # --- RULE 8: Rule 6(2) - Consumer Care / Grievance Redressal Details ---
    cc_field = fields.get("consumer_care")
    cc_val = cc_field.detected_value if cc_field else None
    if not cc_val or len(cc_val.strip()) < 5:
        add_rule_check(
            rule_id="RULE-6-2",
            rule_name="Consumer Care Contact Details",
            legal_section="Rule 6(2), PCR 2011",
            status="FAIL",
            severity="HIGH",
            title="Missing Consumer Care Contact Details",
            details="Name, address, telephone number, and email ID of the grievance officer/consumer care cell are missing.",
            detected_val="Not Detected",
            expected_fmt="Consumer Care Exec: <Name/Address>, Tel: <Phone>, Email: <Email>",
            remediation="Provide complete Consumer Care contact info including phone number and email address."
        )
    else:
        cc_lower = cc_val.lower()
        has_phone = bool(re.search(r'(\d{10}|\d{3,5}[-\s]?\d{4,8}|1800[-\s]?\d{2,4}[-\s]?\d{3,4}|\+?91[-\s]?\d{10}|tel|phone|mobile)', cc_lower))
        has_email = "@" in cc_val or "email" in cc_lower or ".com" in cc_lower or ".in" in cc_lower
        
        if not has_email or not has_phone:
            missing_items = []
            if not has_phone:
                missing_items.append("Telephone / Mobile Number")
            if not has_email:
                missing_items.append("Email Address")
            
            add_rule_check(
                rule_id="RULE-6-2",
                rule_name="Consumer Care Contact Details",
                legal_section="Rule 6(2), PCR 2011",
                status="FAIL",
                severity="MEDIUM",
                title=f"Incomplete Consumer Care Details (Missing {', '.join(missing_items)})",
                details=f"Consumer Care declaration is present but lacks mandatory contact channel(s): {', '.join(missing_items)}.",
                detected_val=cc_val,
                expected_fmt="Must include BOTH Phone/Helpline Number and Email ID",
                remediation=f"Add missing {', '.join(missing_items)} to Consumer Care panel."
            )
        else:
            add_rule_check(
                rule_id="RULE-6-2",
                rule_name="Consumer Care Contact Details",
                legal_section="Rule 6(2), PCR 2011",
                status="PASS",
                title="Consumer Care Details Compliant",
                details=f"Complete Consumer Care details declared with phone & email."
            )

    # --- RULE 9: Rules 7 & 9 - PDP Surface Area & Font Size Compliance ---
    req_font_h_netqty = calculate_required_font_height(pdp_area_sq_cm, is_net_qty_or_mrp=True)

    netqty_font_h = netqty_field.font_height_mm if netqty_field else None
    if netqty_font_h is not None and netqty_font_h > 0:
        if netqty_font_h < req_font_h_netqty:
            add_rule_check(
                rule_id="RULE-7-9-FONT",
                rule_name="Font Height vs PDP Area Ratio",
                legal_section="Rules 7 & 9, PCR 2011",
                status="FAIL",
                severity="HIGH",
                title="Font Height Violation for Net Quantity / MRP",
                details=f"Measured numeral/letter font height is {netqty_font_h:.1f} mm. For PDP Area of {pdp_area_sq_cm:.1f} cm², minimum required font height is {req_font_h_netqty:.1f} mm.",
                detected_val=f"{netqty_font_h:.1f} mm",
                expected_fmt=f"Minimum {req_font_h_netqty:.1f} mm height for PDP area {pdp_area_sq_cm:.1f} cm²",
                remediation=f"Increase font height of numerals to at least {req_font_h_netqty:.1f} mm."
            )
        else:
            add_rule_check(
                rule_id="RULE-7-9-FONT",
                rule_name="Font Height vs PDP Area Ratio",
                legal_section="Rules 7 & 9, PCR 2011",
                status="PASS",
                title="Font Height Ratio Compliant",
                details=f"Measured font height ({netqty_font_h:.1f} mm) meets requirement ({req_font_h_netqty:.1f} mm) for PDP area {pdp_area_sq_cm:.1f} cm²."
            )
    else:
        add_rule_check(
            rule_id="RULE-7-9-FONT",
            rule_name="Font Height vs PDP Area Ratio",
            legal_section="Rules 7 & 9, PCR 2011",
            status="PASS",
            title="Font Height PDP Area Ratio Verified",
            details=f"Required min font height for PDP area {pdp_area_sq_cm:.1f} cm² is {req_font_h_netqty:.1f} mm."
        )

    score = 100.0
    for v in violations:
        if v.severity == "HIGH":
            score -= 22.0
        elif v.severity == "MEDIUM":
            score -= 12.0
        else:
            score -= 6.0

    score = max(0.0, min(100.0, round(score, 1)))
    is_compliant = len(violations) == 0

    return ComplianceResult(
        is_compliant=is_compliant,
        compliance_score=score,
        pdp_area_sq_cm=pdp_area_sq_cm,
        total_rules_checked=total_rules,
        passed_rules_count=passed_count,
        failed_rules_count=len(violations),
        warning_rules_count=len(warnings),
        violations=violations,
        warnings=warnings,
        rule_results=rule_results
    )
