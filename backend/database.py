"""
SQLite Database and Storage Repository for Scanned Packaged Commodities
"""

import sqlite3
import json
import os
from typing import Dict, List, Any, Optional
from datetime import datetime

DB_PATH = os.path.join(os.path.dirname(__file__), "legal_metrology.db")


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    cursor = conn.cursor()
    
    # Products / Inspection Repository Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS products (
        id TEXT PRIMARY KEY,
        product_name TEXT NOT NULL,
        brand TEXT NOT NULL,
        category TEXT NOT NULL,
        manufacturer TEXT,
        country_of_origin TEXT,
        net_quantity TEXT,
        mrp TEXT,
        mfg_date TEXT,
        unit_sale_price TEXT,
        consumer_care TEXT,
        is_compliant INTEGER NOT NULL,
        compliance_score REAL NOT NULL,
        pdp_area_sq_cm REAL NOT NULL,
        total_rules INTEGER NOT NULL,
        failed_rules INTEGER NOT NULL,
        image_path TEXT,
        scan_date TEXT NOT NULL,
        inspector_id TEXT DEFAULT 'INSP-2026-089',
        location TEXT DEFAULT 'Delhi NCR Region',
        declarations_json TEXT,
        violations_json TEXT,
        rule_results_json TEXT
    );
    """)

    # Inspection Notices & Legal Penalty Records Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS legal_notices (
        id TEXT PRIMARY KEY,
        product_id TEXT NOT NULL,
        notice_number TEXT NOT NULL,
        issue_date TEXT NOT NULL,
        offender_name TEXT NOT NULL,
        offender_address TEXT,
        sections_violated TEXT NOT NULL,
        penalty_amount REAL DEFAULT 25000.0,
        status TEXT DEFAULT 'NOTICE DRAFTED',
        FOREIGN KEY(product_id) REFERENCES products(id)
    );
    """)

    conn.commit()
    conn.close()


# Auto-initialize DB on import
init_db()


def save_product_inspection(data: Dict[str, Any]) -> str:
    conn = get_db()
    cursor = conn.cursor()

    declarations_json = json.dumps(data.get("declarations", {}))
    violations_json = json.dumps(data.get("violations", []))
    rule_results_json = json.dumps(data.get("rule_results", []))

    cursor.execute("""
    INSERT OR REPLACE INTO products (
        id, product_name, brand, category, manufacturer, country_of_origin,
        net_quantity, mrp, mfg_date, unit_sale_price, consumer_care,
        is_compliant, compliance_score, pdp_area_sq_cm, total_rules, failed_rules,
        image_path, scan_date, inspector_id, location,
        declarations_json, violations_json, rule_results_json
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        data["id"],
        data.get("product_name", "Packaged Commodity"),
        data.get("brand", "Unknown Brand"),
        data.get("category", "General Packaged Goods"),
        data.get("manufacturer", ""),
        data.get("country_of_origin", ""),
        data.get("net_quantity", ""),
        data.get("mrp", ""),
        data.get("mfg_date", ""),
        data.get("unit_sale_price", ""),
        data.get("consumer_care", ""),
        1 if data.get("is_compliant") else 0,
        data.get("compliance_score", 0.0),
        data.get("pdp_area_sq_cm", 120.0),
        data.get("total_rules", 9),
        data.get("failed_rules", 0),
        data.get("image_path", ""),
        data.get("scan_date", datetime.now().isoformat()),
        data.get("inspector_id", "INSP-2026-089"),
        data.get("location", "Delhi NCR Region"),
        declarations_json,
        violations_json,
        rule_results_json
    ))

    conn.commit()
    conn.close()
    return data["id"]


def get_all_products(
    search: Optional[str] = None,
    category: Optional[str] = None,
    status_filter: Optional[str] = None,
    limit: int = 50
) -> List[Dict[str, Any]]:
    conn = get_db()
    cursor = conn.cursor()

    query = "SELECT * FROM products WHERE 1=1"
    params = []

    if search:
        query += " AND (product_name LIKE ? OR brand LIKE ? OR manufacturer LIKE ? OR id LIKE ?)"
        s = f"%{search}%"
        params.extend([s, s, s, s])

    if category and category != "ALL":
        query += " AND category = ?"
        params.append(category)

    if status_filter == "COMPLIANT":
        query += " AND is_compliant = 1"
    elif status_filter == "NON_COMPLIANT":
        query += " AND is_compliant = 0"
    elif status_filter == "SEVERE_VIOLATION":
        query += " AND is_compliant = 0 AND compliance_score < 60.0"

    query += " ORDER BY scan_date DESC LIMIT ?"
    params.append(limit)

    cursor.execute(query, params)
    rows = cursor.fetchall()
    
    products = []
    for row in rows:
        p = dict(row)
        p["is_compliant"] = bool(p["is_compliant"])
        p["declarations"] = json.loads(p["declarations_json"]) if p["declarations_json"] else {}
        p["violations"] = json.loads(p["violations_json"]) if p["violations_json"] else []
        p["rule_results"] = json.loads(p["rule_results_json"]) if p["rule_results_json"] else []
        products.append(p)

    conn.close()
    return products


def get_product_by_id(product_id: str) -> Optional[Dict[str, Any]]:
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM products WHERE id = ?", (product_id,))
    row = cursor.fetchone()
    conn.close()
    if not row:
        return None

    p = dict(row)
    p["is_compliant"] = bool(p["is_compliant"])
    p["declarations"] = json.loads(p["declarations_json"]) if p["declarations_json"] else {}
    p["violations"] = json.loads(p["violations_json"]) if p["violations_json"] else []
    p["rule_results"] = json.loads(p["rule_results_json"]) if p["rule_results_json"] else []
    return p


def get_dashboard_stats() -> Dict[str, Any]:
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM products")
    total_scans = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM products WHERE is_compliant = 1")
    compliant_scans = cursor.fetchone()[0]

    non_compliant_scans = total_scans - compliant_scans
    compliance_rate = round((compliant_scans / total_scans * 100.0), 1) if total_scans > 0 else 100.0

    cursor.execute("SELECT COUNT(*) FROM products WHERE is_compliant = 0 AND compliance_score < 60.0")
    severe_violations = cursor.fetchone()[0]

    cursor.execute("""
    SELECT category, COUNT(*) as cnt, SUM(CASE WHEN is_compliant=1 THEN 1 ELSE 0 END) as comp_cnt 
    FROM products GROUP BY category
    """)
    cat_rows = cursor.fetchall()
    category_stats = [
        {
            "category": r["category"],
            "total": r["cnt"],
            "compliant": r["comp_cnt"],
            "non_compliant": r["cnt"] - r["comp_cnt"],
            "compliance_rate": round((r["comp_cnt"] / r["cnt"] * 100.0), 1) if r["cnt"] > 0 else 0.0
        }
        for r in cat_rows
    ]

    cursor.execute("SELECT violations_json FROM products WHERE is_compliant = 0")
    v_rows = cursor.fetchall()
    violation_rule_counts = {}
    for r in v_rows:
        if r[0]:
            viols = json.loads(r[0])
            for v in viols:
                rule_id = v.get("rule_id", "UNKNOWN")
                rule_name = v.get("rule_name", "Rule Violation")
                if rule_id not in violation_rule_counts:
                    violation_rule_counts[rule_id] = {"rule_id": rule_id, "rule_name": rule_name, "count": 0}
                violation_rule_counts[rule_id]["count"] += 1

    top_violated_rules = sorted(list(violation_rule_counts.values()), key=lambda x: x["count"], reverse=True)

    conn.close()
    return {
        "total_scans": total_scans,
        "compliant_scans": compliant_scans,
        "non_compliant_scans": non_compliant_scans,
        "compliance_rate": compliance_rate,
        "severe_violations": severe_violations,
        "category_stats": category_stats,
        "top_violated_rules": top_violated_rules
    }
