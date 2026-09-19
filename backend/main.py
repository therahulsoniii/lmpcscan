"""
FastAPI Server for Legal Metrology Packaged Commodities Compliance Checking System
"""

import os
import json
import csv
from io import StringIO
from typing import Optional, List
from fastapi import FastAPI, File, UploadFile, Form, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response, StreamingResponse
from fastapi.staticfiles import StaticFiles

from database import (
    init_db, save_product_inspection, get_all_products,
    get_product_by_id, get_dashboard_stats
)
from sample_generator import generate_all_samples, SAMPLES_DIR
from ai_engine import process_packaging_image
from pdf_generator import generate_compliance_pdf

app = FastAPI(
    title="Legal Metrology Compliance Checking System API",
    description="Automated label scanning, declaration extraction, rule-based verification under LM PCR 2011",
    version="1.0.0"
)

# Enable CORS for frontend cross-origin requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount sample image files directory statically
os.makedirs(SAMPLES_DIR, exist_ok=True)
app.mount("/static/samples", StaticFiles(directory=SAMPLES_DIR), name="samples")

# Global in-memory cache of synthetic samples
SYNTHETIC_SAMPLES = {}


@app.on_event("startup")
def startup_event():
    init_db()
    # Generate synthetic packaging samples and seed DB if empty
    samples = generate_all_samples()
    for s in samples:
        SYNTHETIC_SAMPLES[s["id"]] = s
        save_product_inspection(s)


@app.get("/api/health")
def health_check():
    return {"status": "healthy", "system": "Legal Metrology Compliance Engine", "version": "1.0.0"}


@app.get("/api/samples")
def get_sample_products():
    """
    Returns preset synthetic package packaging samples for instant demonstration.
    """
    return list(SYNTHETIC_SAMPLES.values())


@app.post("/api/scan")
async def scan_product_label(
    file: Optional[UploadFile] = File(None),
    sample_id: Optional[str] = Form(None),
    pdp_area_sq_cm: float = Form(120.0),
    product_name: Optional[str] = Form(None),
    brand: Optional[str] = Form(None),
    category: Optional[str] = Form(None)
):
    """
    Scans a packaging image or sample product ID, extracts mandatory declarations, and evaluates compliance.
    """
    if sample_id and sample_id in SYNTHETIC_SAMPLES:
        sample_preset = SYNTHETIC_SAMPLES[sample_id]
        img_path = sample_preset["image_path"]
        result = process_packaging_image(img_path, pdp_area_sq_cm=pdp_area_sq_cm, preset_sample=sample_preset)
    elif file:
        upload_dir = os.path.join(os.path.dirname(__file__), "uploads")
        os.makedirs(upload_dir, exist_ok=True)
        img_path = os.path.join(upload_dir, file.filename)
        with open(img_path, "wb") as f:
            f.write(await file.read())
        
        result = process_packaging_image(img_path, pdp_area_sq_cm=pdp_area_sq_cm)
    else:
        raise HTTPException(status_code=400, detail="Please upload a package image file or select a sample_id.")

    if product_name:
        result["product_name"] = product_name
    if brand:
        result["brand"] = brand
    if category:
        result["category"] = category

    save_product_inspection(result)
    return result


@app.get("/api/products")
def list_products(
    search: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    status: Optional[str] = Query(None),
    limit: int = Query(50)
):
    """
    Retrieves scanned products from repository with search & status filters.
    """
    return get_all_products(search=search, category=category, status_filter=status, limit=limit)


@app.get("/api/products/{product_id}")
def get_product_details(product_id: str):
    """
    Retrieves full details of a specific product inspection.
    """
    product = get_product_by_id(product_id)
    if not product:
        raise HTTPException(status_code=404, detail=f"Product inspection '{product_id}' not found.")
    return product


@app.get("/api/reports/{product_id}/pdf")
def download_inspection_pdf(product_id: str):
    """
    Generates and streams official Legal Metrology inspection PDF certificate.
    """
    product = get_product_by_id(product_id)
    if not product:
        raise HTTPException(status_code=404, detail=f"Product inspection '{product_id}' not found.")
    
    pdf_bytes = generate_compliance_pdf(product)
    filename = f"Legal_Metrology_Inspection_{product_id}.pdf"
    
    return Response(
        content=pdf_bytes,
        media_type="application/pdf",
        headers={"Content-Disposition": f"attachment; filename={filename}"}
    )


@app.get("/api/reports/{product_id}/export")
def export_inspection_data(product_id: str, format: str = Query("json")):
    """
    Exports inspection report in JSON or CSV editable format.
    """
    product = get_product_by_id(product_id)
    if not product:
        raise HTTPException(status_code=404, detail=f"Product inspection '{product_id}' not found.")

    if format.lower() == "csv":
        output = StringIO()
        writer = csv.writer(output)
        writer.writerow(["Inspection ID", "Product Name", "Brand", "Category", "Status", "Compliance Score %", "Total Rules", "Failed Rules", "Scan Date"])
        writer.writerow([
            product.get("id"),
            product.get("product_name"),
            product.get("brand"),
            product.get("category"),
            "COMPLIANT" if product.get("is_compliant") else "NON_COMPLIANT",
            product.get("compliance_score"),
            product.get("total_rules"),
            product.get("failed_rules"),
            product.get("scan_date")
        ])
        
        writer.writerow([])
        writer.writerow(["VIOLATIONS BREAKDOWN"])
        writer.writerow(["Rule ID", "Rule Name", "Legal Section", "Severity", "Violation Title", "Details", "Remediation"])
        for v in product.get("violations", []):
            writer.writerow([
                v.get("rule_id"), v.get("rule_name"), v.get("legal_section"),
                v.get("severity"), v.get("title"), v.get("violation_details"), v.get("remediation")
            ])

        return Response(
            content=output.getvalue(),
            media_type="text/csv",
            headers={"Content-Disposition": f"attachment; filename=Inspection_{product_id}.csv"}
        )
    else:
        return product


@app.get("/api/dashboard/stats")
def get_dashboard_analytics():
    """
    Retrieves enforcement dashboard stats, compliance rates, category breakdown, top non-compliant rules.
    """
    return get_dashboard_stats()
