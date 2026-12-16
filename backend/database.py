import sqlite3
import json
import os
from typing import List, Dict, Any, Optional

DB_PATH = os.path.join(os.path.dirname(__file__), "spatial_studio.db")

def get_db_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db() -> None:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS knowledge_chunks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tenant_id TEXT NOT NULL,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            embedding TEXT,
            metadata TEXT
        )
    """)
    conn.commit()
    
    # Check chunk count; if less than 15, re-seed with Invaraxis chunks
    cursor.execute("SELECT COUNT(*) as count FROM knowledge_chunks")
    row = cursor.fetchone()
    if not row or row["count"] < 15:
        cursor.execute("DELETE FROM knowledge_chunks")
        seed_chunks = [
            # Invaraxis Core Chunks (12 comprehensive chunks)
            (
                "invaraxis_core",
                "Multimodal Drawing & Spatial Intake",
                "Parsing 2D structural drawings, PDFs, and field scans into structured geometric representations alongside RhinoCommon / Grasshopper live-links and STEP, IFC, and DSTV fabrication packets.",
                json.dumps([0.18, 0.89, 0.35, 0.76]),
                json.dumps({"category": "intake", "formats": "STEP, IFC, DSTV"})
            ),
            (
                "invaraxis_core",
                "Deterministic B-Rep & DFM Constraint Verification",
                "Enforcing AISC connection tolerances, seismic compliance checks (CBC/IBC), clash resolution, and manufacturing constraints (DFM) with a fail-closed exception gate (<95% confidence or tolerance violation) before CNC beam-line export.",
                json.dumps([0.24, 0.82, 0.42, 0.69]),
                json.dumps({"category": "dfm", "gate": "fail-closed"})
            ),
            (
                "invaraxis_core",
                "Sub-20ms Vector & Geometry Cache Telemetry",
                "Comparing 14ms cached contiguous memory lookup against 420ms uncached retrieval, alongside C++/Python constraint solver execution metrics for hyperscale data center secondary steel scopes.",
                json.dumps([0.20, 0.86, 0.38, 0.72]),
                json.dumps({"category": "telemetry", "latency_ms": 14})
            ),
            (
                "invaraxis_core",
                "Zero-Trust Multi-Tenant RLS Isolation",
                "Cryptographic tenant isolation ensuring zero data leakage across isolated vector memory spaces with dedicated GPU virtualization for enterprise structural engineering.",
                json.dumps([0.22, 0.84, 0.40, 0.70]),
                json.dumps({"category": "security", "rls": "active"})
            ),
            (
                "data_center_steel",
                "Hyperscale Data Center Equipment Platforms & Pipe Racks",
                "Specialized secondary steel structural scopes engineered for hyperscale data centers, including equipment support platforms, heavy-load pipe racks, and mechanical mezzanine framing.",
                json.dumps([0.31, 0.64, 0.82, 0.46]),
                json.dumps({"category": "scopes", "scope": "equipment platforms & pipe racks"})
            ),
            (
                "data_center_steel",
                "Cable Tray Supports, Stairs, Handrails & Ladders",
                "Automated modeling and deterministic DFM verification for cable tray suspension brackets, industrial stairs, vertical ladders, and OSHA/IBC compliant handrail assemblies.",
                json.dumps([0.29, 0.67, 0.79, 0.48]),
                json.dumps({"category": "secondary_steel", "compliance": "OSHA/IBC"})
            ),
            (
                "data_center_steel",
                "Structural Steel ARR Growth Trajectory",
                "Projected ARR growth trajectory scaling from $0.8M in 2026 to $32M baseline ($96M stretch) by 2031 across hyperscale data center builders and structural steel fabricators.",
                json.dumps([0.33, 0.61, 0.85, 0.44]),
                json.dumps({"category": "arr", "trajectory_2031": "$96M"})
            ),
            (
                "data_center_steel",
                "CNC Beam-Line Packet Automation",
                "Automating DSTV and NC file generation for drill lines, coping machines, and saw stations with 100% geometric accuracy and zero manual translation error.",
                json.dumps([0.27, 0.68, 0.78, 0.50]),
                json.dumps({"category": "cnc", "format": "DSTV"})
            ),
            (
                "computational_geometry",
                "RhinoCommon & Grasshopper Live-Link Integration",
                "Bi-directional parametric modeling integration enabling real-time algorithmic geometry generation and instant constraint propagation across complex spatial networks.",
                json.dumps([0.78, 0.23, 0.58, 0.92]),
                json.dumps({"category": "geometry", "kernel": "Grasshopper live-link"})
            ),
            (
                "computational_geometry",
                "AISC Connection & Seismic Compliance Solvers",
                "High-performance C++ and Python constraint solvers verifying shear tabs, moment connections, bolt shear capacity, and seismic drift ratios instantaneously.",
                json.dumps([0.74, 0.25, 0.60, 0.88]),
                json.dumps({"category": "solvers", "standard": "AISC / CBC / IBC"})
            ),
            (
                "computational_geometry",
                "Competitive Benchmarking vs Legacy CAD & Spreadsheets",
                "Outperforming legacy manual CAD checking and static spreadsheet tracking by combining deterministic B-Rep topology validation with real-time AI spatial indexing.",
                json.dumps([0.76, 0.21, 0.55, 0.90]),
                json.dumps({"category": "competition", "advantage": "deterministic B-Rep DFM"})
            ),
            (
                "computational_geometry",
                "Automated Clash Resolution & Clearance Auditing",
                "Real-time spatial clash detection auditing MEP utilities, cable trays, and structural steel members to prevent costly field re-spins.",
                json.dumps([0.80, 0.20, 0.62, 0.94]),
                json.dumps({"category": "clash", "audit": "real-time"})
            ),
            # Legacy Tenants for test compatibility
            (
                "agentpress",
                "Vector Knowledge Index v4",
                "Primary embedding space for tenant telemetry, autonomous agent orchestration, and behavioral analytics across distributed nodes.",
                json.dumps([0.15, 0.88, 0.32, 0.74]),
                json.dumps({"category": "telemetry", "version": "4.2"})
            ),
            (
                "timple_ai",
                "Timple Neural Synthesizer",
                "Advanced spatial AI agent framework for predictive workflow automation and real-time visualization dashboards.",
                json.dumps([0.31, 0.62, 0.84, 0.45]),
                json.dumps({"category": "ai_core", "framework": "Timple-v3"})
            ),
            (
                "irukadark",
                "Irukadark Low-Latency Grid",
                "Ultra-fast edge computing mesh engineered to achieve sub-100ms micro-task execution across distributed geographic zones.",
                json.dumps([0.76, 0.21, 0.55, 0.90]),
                json.dumps({"category": "edge", "latency_target_ms": 100})
            )
        ]
        
        cursor.executemany("""
            INSERT INTO knowledge_chunks (tenant_id, title, content, embedding, metadata)
            VALUES (?, ?, ?, ?, ?)
        """, seed_chunks)
        conn.commit()
    conn.close()

def fetch_chunks_for_tenant(tenant_id: str) -> List[Dict[str, Any]]:
    conn = get_db_connection()
    cursor = conn.cursor()
    # Enforce strict row-level tenant isolation: WHERE tenant_id = ?
    cursor.execute("""
        SELECT id, tenant_id, title, content, embedding, metadata
        FROM knowledge_chunks
        WHERE tenant_id = ?
    """, (tenant_id.lower().strip(),))
    rows = cursor.fetchall()
    conn.close()
    
    results = []
    for r in rows:
        emb = []
        try:
            if r["embedding"]:
                emb = json.loads(r["embedding"])
        except Exception:
            emb = []
            
        meta = {}
        try:
            if r["metadata"]:
                meta = json.loads(r["metadata"])
        except Exception:
            meta = {}
            
        results.append({
            "chunk_id": r["id"],
            "tenant_id": r["tenant_id"],
            "title": r["title"],
            "content": r["content"],
            "embedding": emb,
            "metadata": meta
        })
    return results
