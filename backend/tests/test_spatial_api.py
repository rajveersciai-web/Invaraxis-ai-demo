import pytest
from fastapi.testclient import TestClient
from backend.main import app, init_db
from backend.database import fetch_chunks_for_tenant

client = TestClient(app)

def setup_module(module):
    init_db()

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert data["database"] == "connected"

def test_tenant_query_retrieval():
    response = client.post("/v1/retrieve", json={
        "tenant_id": "invaraxis_core",
        "query": "B-Rep RhinoCommon AISC structural steel DFM"
    })
    assert response.status_code == 200
    data = response.json()
    assert data["resolved_tenant"] == "invaraxis_core"
    assert "synthesized_answer" in data
    assert isinstance(data["citations"], list)
    assert 0.0 <= data["semantic_score"] <= 1.0

def test_tenant_isolation():
    # Query for invaraxis_core
    resp_lever = client.post("/v1/retrieve", json={
        "tenant_id": "invaraxis_core",
        "query": "AISC structural steel tolerance"
    })
    assert resp_lever.status_code == 200
    data_lever = resp_lever.json()
    for cite in data_lever["citations"]:
        # Verify citations pertain to invaraxis_core chunks, not optic_kernel physics
        assert "Deterministic Physics-Aware Constraint Kernel" not in cite["content"]

    # Query for optic_kernel
    resp_optic = client.post("/v1/retrieve", json={
        "tenant_id": "optic_kernel",
        "query": "physics constraint propagation kernel"
    })
    assert resp_optic.status_code == 200
    data_optic = resp_optic.json()
    assert data_optic["resolved_tenant"] == "optic_kernel"
    assert len(data_optic["citations"]) > 0

def test_pydantic_validation_error():
    # Missing query should fail validation (HTTP 422)
    response = client.post("/v1/retrieve", json={
        "tenant_id": "invaraxis_core"
    })
    assert response.status_code == 422

def test_tenant_auto_fallback():
    # If tenant_id is omitted or empty, defaults to invaraxis_core
    response = client.post("/v1/retrieve", json={
        "query": "ITAR isolation"
    })
    assert response.status_code == 200
    data = response.json()
    assert data["resolved_tenant"] == "invaraxis_core"

def test_vague_query_rewrite_retry_and_tenant_isolation():
    # Send a vague/indirect query that initial scoring (<0.25) will fail, triggering rewrite retry
    response = client.post("/v1/retrieve", json={
        "tenant_id": "invaraxis_core",
        "query": "vague_indirect_test_query_xyz"
    })
    assert response.status_code == 200
    data = response.json()
    assert data["resolved_tenant"] == "invaraxis_core"
    assert data["query_rewritten"] is True
    assert data["rewritten_query"] is not None
    assert isinstance(data["citations"], list)
    
    # Verify strict tenant_id isolation (no cross-tenant leakage)
    for cite in data["citations"]:
        assert "optic_kernel" not in cite["content"].lower()
        assert "aerospace_bids" not in cite["content"].lower()

def test_vague_query_rewrite_retry_aerospace_bids():
    # Send vague query for aerospace_bids to verify query rewrite retry and recovery with tenant isolation
    response = client.post("/v1/retrieve", json={
        "tenant_id": "aerospace_bids",
        "query": "completely_obscure_query_999"
    })
    assert response.status_code == 200
    data = response.json()
    assert data["resolved_tenant"] == "aerospace_bids"
    assert data["query_rewritten"] is True
    assert data["rewritten_query"] is not None
    assert isinstance(data["citations"], list)
    for cite in data["citations"]:
        assert "Aryan Blourchian" not in cite["content"]
        assert "Deterministic Physics" not in cite["content"]
