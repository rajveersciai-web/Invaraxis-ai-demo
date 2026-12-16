import React from 'react';
import { Layers, Cpu, Shield, Zap, Activity } from 'lucide-react';

export const SystemArchitecture: React.FC = () => {
  return (
    <div className="architecture-page">
      <div className="arch-hero">
        <div className="badge" style={{ margin: '0 auto' }}>
          <Layers size={14} /> B-Rep Spatial Telemetry & DFM Infrastructure
        </div>
        <h2>Invaraxis System Architecture</h2>
        <p>
          Inspect the enterprise-grade B-Rep spatial indexing pipeline, deterministic tolerance solvers, and multi-tenant RLS isolation.
        </p>
      </div>

      <div className="pipeline-diagram glass-panel">
        <h3 style={{ fontSize: '1.25rem', fontWeight: 600, display: 'flex', alignItems: 'center', gap: '0.5rem', color: '#fff' }}>
          <Activity size={18} color="#22d3ee" /> B-Rep Spatial Indexing & DFM Pipeline
        </h3>
        <div className="pipeline-steps">
          <div className="pipeline-node">
            <span className="pipeline-node-title">1. Multimodal Intake</span>
            <span className="pipeline-node-sub">2D PDFs / Rhino Link</span>
          </div>
          <span className="pipeline-arrow">→</span>
          <div className="pipeline-node">
            <span className="pipeline-node-title">2. B-Rep Topology Index</span>
            <span className="pipeline-node-sub">STEP / IFC / DSTV Packets</span>
          </div>
          <span className="pipeline-arrow">→</span>
          <div className="pipeline-node">
            <span className="pipeline-node-title">3. AISC & Seismic Solver</span>
            <span className="pipeline-node-sub">C++/Python DFM Engine</span>
          </div>
          <span className="pipeline-arrow">→</span>
          <div className="pipeline-node">
            <span className="pipeline-node-title">4. CNC Beam-Line Dispatch</span>
            <span className="pipeline-node-sub">Fail-Closed Gate (&lt;95%)</span>
          </div>
        </div>
      </div>

      <div className="arch-grid">
        <div className="arch-card">
          <div className="arch-card-icon">
            <Cpu size={24} />
          </div>
          <h3>Multi-Tenant RLS Isolation</h3>
          <p>
            Cryptographic tenant partitions ensure zero data leakage across isolated vector geometry memory spaces with dedicated GPU virtualization.
          </p>
          <div className="arch-metrics">
            <span className="metric-label">Isolation Integrity</span>
            <span className="metric-value">99.999%</span>
          </div>
        </div>

        <div className="arch-card">
          <div className="arch-card-icon">
            <Zap size={24} />
          </div>
          <h3>Sub-20ms Geometry Cache</h3>
          <p>
            Comparing 14ms cached contiguous memory lookup against 420ms uncached retrieval for real-time B-Rep manipulation.
          </p>
          <div className="arch-metrics">
            <span className="metric-label">Cached Latency</span>
            <span className="metric-value">14.0 ms</span>
          </div>
        </div>

        <div className="arch-card">
          <div className="arch-card-icon">
            <Shield size={24} />
          </div>
          <h3>Deterministic DFM Verification</h3>
          <p>
            Enforcing AISC connection tolerances, seismic CBC/IBC compliance, and fail-closed exception gating prior to CNC beam-line export.
          </p>
          <div className="arch-metrics">
            <span className="metric-label">Compliance Yield</span>
            <span className="metric-value">99.8%</span>
          </div>
        </div>
      </div>
    </div>
  );
};
