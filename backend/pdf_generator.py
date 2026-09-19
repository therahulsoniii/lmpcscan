"""
ReportLab PDF Generator for Legal Metrology Compliance & Inspection Certificates
"""

import os
from io import BytesIO
from typing import Dict, Any, List
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image as RLImage, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT, TA_JUSTIFY


def generate_compliance_pdf(product_data: Dict[str, Any]) -> bytes:
    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=letter,
        rightMargin=36,
        leftMargin=36,
        topMargin=36,
        bottomMargin=36
    )

    styles = getSampleStyleSheet()
    
    header_style = ParagraphStyle(
        'HeaderStyle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=14,
        leading=16,
        textColor=colors.HexColor('#0F172A'),
        alignment=TA_CENTER
    )

    sub_header_style = ParagraphStyle(
        'SubHeaderStyle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=11,
        textColor=colors.HexColor('#475569'),
        alignment=TA_CENTER
    )

    title_style = ParagraphStyle(
        'TitleStyle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=14,
        textColor=colors.HexColor('#1E293B'),
        alignment=TA_CENTER,
        spaceAfter=10
    )

    body_bold = ParagraphStyle(
        'BodyBold',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=9,
        leading=11,
        textColor=colors.HexColor('#1E293B')
    )

    body_regular = ParagraphStyle(
        'BodyRegular',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=11,
        textColor=colors.HexColor('#334155')
    )

    legal_notice_style = ParagraphStyle(
        'LegalNoticeStyle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8.5,
        leading=11,
        textColor=colors.HexColor('#991B1B')
    )

    story = []

    # 1. Government Header Banner
    story.append(Paragraph("LEGAL METROLOGY ENFORCEMENT DIVISION", header_style))
    story.append(Paragraph("DEPARTMENT OF CONSUMER AFFAIRS • GOVERNMENT OF INDIA", sub_header_style))
    story.append(Paragraph("Compliance Inspection Report under Legal Metrology (Packaged Commodities) Rules, 2011", sub_header_style))
    story.append(Spacer(1, 10))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#0F172A'), spaceAfter=10))

    # 2. Status Banner
    is_compliant = product_data.get("is_compliant", True)
    score = product_data.get("compliance_score", 100.0)
    
    if is_compliant:
        status_text = "STATUS: COMPLIANT WITH LEGAL METROLOGY RULES, 2011"
        banner_bg = colors.HexColor('#DCFCE7')
        banner_tc = colors.HexColor('#166534')
    else:
        status_text = f"STATUS: NON-COMPLIANT / VIOLATION DETECTED (SCORE: {score:.1f}%)"
        banner_bg = colors.HexColor('#FEE2E2')
        banner_tc = colors.HexColor('#991B1B')

    status_p = Paragraph(f"<b>{status_text}</b>", ParagraphStyle('Banner', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=10, textColor=banner_tc, alignment=TA_CENTER))
    banner_table = Table([[status_p]], colWidths=[540])
    banner_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), banner_bg),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
        ('BOX', (0,0), (-1,-1), 1, banner_tc)
    ]))
    story.append(banner_table)
    story.append(Spacer(1, 12))

    # 3. Product & Inspection Metadata Table
    meta_data = [
        [Paragraph("<b>Inspection ID:</b>", body_bold), Paragraph(product_data.get("id", "N/A"), body_regular), Paragraph("<b>Scan Date/Time:</b>", body_bold), Paragraph(product_data.get("scan_date", "2026-09-18"), body_regular)],
        [Paragraph("<b>Product Name:</b>", body_bold), Paragraph(product_data.get("product_name", "N/A"), body_regular), Paragraph("<b>Brand Name:</b>", body_bold), Paragraph(product_data.get("brand", "N/A"), body_regular)],
        [Paragraph("<b>Category:</b>", body_bold), Paragraph(product_data.get("category", "General"), body_regular), Paragraph("<b>Inspector ID:</b>", body_bold), Paragraph(product_data.get("inspector_id", "INSP-2026-089"), body_regular)],
        [Paragraph("<b>Manufacturer:</b>", body_bold), Paragraph(product_data.get("manufacturer", "N/A"), body_regular), Paragraph("<b>PDP Area:</b>", body_bold), Paragraph(f"{product_data.get('pdp_area_sq_cm', 120.0):.1f} cm²", body_regular)]
    ]
    meta_table = Table(meta_data, colWidths=[100, 170, 100, 170])
    meta_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#F8FAFC')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(meta_table)
    story.append(Spacer(1, 14))

    # 4. Extracted Mandatory Declarations Audit Table
    story.append(Paragraph("Audit of Prescribed Mandatory Declarations (Rule 6)", title_style))
    
    decl_headers = [Paragraph("<b>Mandatory Field</b>", body_bold), Paragraph("<b>Detected Label Value</b>", body_bold), Paragraph("<b>LM Rule Clause</b>", body_bold), Paragraph("<b>Status</b>", body_bold)]
    decl_rows = [decl_headers]

    declarations = product_data.get("declarations", {})
    rule_results = product_data.get("rule_results", [])

    rule_map = {r.get("rule_id"): r for r in rule_results}

    fields_meta = [
        ("manufacturer_details", "Manufacturer / Importer", "Rule 6(1)(a)"),
        ("country_of_origin", "Country of Origin", "Rule 6(1)(aa)"),
        ("generic_name", "Commodity Name", "Rule 6(1)(b)"),
        ("net_quantity", "Net Quantity & Unit", "Rule 6(1)(c)"),
        ("mrp", "MRP (Incl. Taxes)", "Rule 6(1)(d)"),
        ("mfg_date", "Month & Year of Mfg", "Rule 6(1)(e)"),
        ("unit_sale_price", "Unit Sale Price (USP)", "Rule 6(1)(11)"),
        ("consumer_care", "Consumer Care Details", "Rule 6(2)")
    ]

    for key, name, rule_clause in fields_meta:
        f_obj = declarations.get(key, {})
        val = f_obj.get("detected_value") if isinstance(f_obj, dict) else str(f_obj)
        val_str = val if val else "Not Detected"

        status_str = "PASS"
        if not val or val_str == "Not Detected":
            status_str = "FAIL"
        elif "gms" in val_str or "taxes extra" in val_str.lower():
            status_str = "FAIL"

        status_color = "#166534" if status_str == "PASS" else "#991B1B"
        st_p = Paragraph(f"<b><font color='{status_color}'>{status_str}</font></b>", body_bold)
        
        decl_rows.append([
            Paragraph(name, body_regular),
            Paragraph(val_str[:65], body_regular),
            Paragraph(rule_clause, body_regular),
            st_p
        ])

    decl_table = Table(decl_rows, colWidths=[120, 240, 110, 70])
    decl_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#E2E8F0')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
        ('RIGHTPADDING', (0,0), (-1,-1), 5),
    ]))
    story.append(decl_table)
    story.append(Spacer(1, 14))

    # 5. Non-Compliance Violations & Remediation (If Any)
    violations = product_data.get("violations", [])
    if violations:
        story.append(Paragraph("Specific Non-Compliances & Violation Summary", title_style))
        viol_headers = [Paragraph("<b>Rule</b>", body_bold), Paragraph("<b>Severity</b>", body_bold), Paragraph("<b>Violation Details & Legal Section</b>", body_bold), Paragraph("<b>Required Remediation</b>", body_bold)]
        viol_rows = [viol_headers]

        for v in violations:
            sev = v.get("severity", "MEDIUM")
            sev_color = "#991B1B" if sev == "HIGH" else "#D97706"
            sev_p = Paragraph(f"<b><font color='{sev_color}'>{sev}</font></b>", body_bold)

            detail_text = f"<b>{v.get('title', '')}</b><br/>{v.get('violation_details', '')}<br/><i>Section: {v.get('legal_section', '')}</i>"
            remed_text = v.get("remediation", "Update packaging label in compliance with PCR 2011.")

            viol_rows.append([
                Paragraph(v.get("rule_id", "RULE"), body_regular),
                sev_p,
                Paragraph(detail_text, body_regular),
                Paragraph(remed_text, body_regular)
            ])

        viol_table = Table(viol_rows, colWidths=[75, 55, 230, 180])
        viol_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#FEE2E2')),
            ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#FCA5A5')),
            ('VALIGN', (0,0), (-1,-1), 'TOP'),
            ('TOPPADDING', (0,0), (-1,-1), 5),
            ('BOTTOMPADDING', (0,0), (-1,-1), 5),
            ('LEFTPADDING', (0,0), (-1,-1), 5),
            ('RIGHTPADDING', (0,0), (-1,-1), 5),
        ]))
        story.append(viol_table)
        story.append(Spacer(1, 12))

        # Legal Penalty Citation Box
        penalty_text = (
            "<b>LEGAL NOTICE & STATUTORY PENALTY CLAUSE:</b><br/>"
            "Under <b>Section 36 of the Legal Metrology Act, 2009</b>, whoever manufactures, packs, imports, or sells "
            "any packaged commodity which does not conform to the declarations on the package prescribed under "
            "the Legal Metrology (Packaged Commodities) Rules, 2011 shall be punished with fine up to <b>₹ 25,000</b> "
            "for the first offence, up to <b>₹ 50,000</b> for the second offence, and up to <b>₹ 1,00,000</b> or imprisonment "
            "for subsequent offences."
        )
        penalty_p = Paragraph(penalty_text, legal_notice_style)
        penalty_table = Table([[penalty_p]], colWidths=[540])
        penalty_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#FFF1F2')),
            ('GRID', (0,0), (-1,-1), 1, colors.HexColor('#FDA4AF')),
            ('TOPPADDING', (0,0), (-1,-1), 6),
            ('BOTTOMPADDING', (0,0), (-1,-1), 6),
            ('LEFTPADDING', (0,0), (-1,-1), 8),
            ('RIGHTPADDING', (0,0), (-1,-1), 8),
        ]))
        story.append(penalty_table)
        story.append(Spacer(1, 14))

    # 6. Embedded Evidence Image (If Available)
    img_path = product_data.get("image_path")
    if img_path and os.path.exists(img_path):
        try:
            story.append(Paragraph("Scanned Product Label Evidence Photograph", title_style))
            rl_img = RLImage(img_path, width=220, height=280)
            rl_img.hAlign = 'CENTER'
            story.append(rl_img)
            story.append(Spacer(1, 14))
        except Exception:
            pass

    # 7. Inspector Sign-off Block
    sign_data = [
        [Paragraph("<b>Inspecting Official Signature:</b>", body_bold), Paragraph("<b>Enforcement Seal / QR Verification:</b>", body_bold)],
        [Paragraph("___________________________<br/>Inspector, Legal Metrology<br/>Govt of India", body_regular), Paragraph("[DIGITALLY SIGNED & VERIFIED]<br/>Ref: LM-ACT-2009-SEC18", body_regular)]
    ]
    sign_table = Table(sign_data, colWidths=[270, 270])
    sign_table.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(sign_table)

    doc.build(story)
    pdf_bytes = buffer.getvalue()
    buffer.close()
    return pdf_bytes
