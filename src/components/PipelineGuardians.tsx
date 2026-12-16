import React from 'react';
import { ShieldCheck, Lock, Zap, Cpu, Key } from 'lucide-react';

export const PipelineGuardians: React.FC = () => {
  const guardians = [
    {
      name: 'AISC Connection Tolerance Validator',
      role: 'Structural Shield',
      desc: 'Rigorously enforces AISC connection tolerances and moment/shear plate limits across all incoming structural geometry models.',
      icon: <ShieldCheck size={24} color="#22d3ee" />,
      color: '#22d3ee',
      char: '🔩',
    },
    {
      name: 'Seismic CBC / IBC Compliance Gate',
      role: 'Code Adherence Shield',
      desc: 'Continuously verifies seismic load paths, lateral bracing requirements, and drift limits against CBC and IBC building codes.',
      icon: <Lock size={24} color="#c084fc" />,
      color: '#c084fc',
      char: '🏛️',
    },
    {
      name: 'Sub-20ms Geometry RAM Cache',
      role: 'High-Speed B-Rep Engine',
      desc: 'Caches computed B-Rep spatial indices in high-speed RAM vectors to achieve 14ms contiguous memory lookups.',
      icon: <Zap size={24} color="#34d399" />,
      color: '#34d399',
      char: '⚡',
    },
    {
      name: 'Fail-Closed DFM Exception Gate',
      role: 'Manufacturing Protection',
      desc: 'Triggers fail-closed abstention if confidence drops below 95% or manufacturing tolerance violations occur before CNC export.',
      icon: <Cpu size={24} color="#fbbf24" />,
      color: '#fbbf24',
      char: '🛡️',
    },
    {
      name: 'Multi-Tenant RLS Vault',
      role: 'Cryptographic Isolation',
      desc: 'Enforces strict WHERE tenant_id = ? isolation across all CAD databases, guaranteeing absolute privacy between enterprise clients.',
      icon: <Key size={24} color="#f87171" />,
      color: '#f87171',
      char: '🔐',
    },
  ];

  return (
    <div className="glass-panel" style={{ padding: '2rem', display: 'flex', flexDirection: 'column', gap: '1.5rem', width: '100%', boxSizing: 'border-box' }}>
      <div>
        <span style={{ fontSize: '0.75rem', fontFamily: 'var(--font-mono)', color: 'var(--accent-purple)' }}>
          SCROLL SECTION 3 — CTO SECURITY & B-REP GUARDIANS
        </span>
        <h2 style={{ fontSize: '1.35rem', fontWeight: 700, color: '#fff', margin: '0.2rem 0 0 0', display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
          🛡️ The Invaraxis Pipeline Guardians
        </h2>
        <p style={{ color: 'var(--text-secondary)', fontSize: '0.9rem', margin: '0.5rem 0 0 0', lineHeight: 1.5 }}>
          Five specialized engineering & compliance guardians protecting production pipelines 24/7 against tolerance violations, seismic non-compliance, and cross-tenant data leaks.
        </p>
      </div>

      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(260px, 1fr))', gap: '1.25rem' }}>
        {guardians.map((g, idx) => (
          <div
            key={idx}
            style={{
              background: 'rgba(20, 22, 32, 0.8)',
              border: `1px solid ${g.color}40`,
              borderRadius: '16px',
              padding: '1.5rem',
              display: 'flex',
              flexDirection: 'column',
              gap: '0.75rem',
              position: 'relative',
              overflow: 'hidden',
              boxShadow: '0 4px 20px rgba(0, 0, 0, 0.3)',
              transition: 'transform 0.3s ease, box-shadow 0.3s ease',
            }}
          >
            <div
              style={{
                position: 'absolute',
                top: '-15px',
                right: '-15px',
                width: '70px',
                height: '70px',
                borderRadius: '50%',
                background: `${g.color}15`,
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'center',
                fontSize: '2rem',
              }}
            >
              {g.char}
            </div>

            <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
              <div style={{ padding: '0.4rem', borderRadius: '8px', background: `${g.color}15`, border: `1px solid ${g.color}40` }}>
                {g.icon}
              </div>
              <div>
                <div style={{ fontSize: '0.7rem', fontFamily: 'var(--font-mono)', color: g.color }}>
                  GUARDIAN #{idx + 1}
                </div>
                <div style={{ fontSize: '0.9rem', fontWeight: 700, color: '#fff' }}>{g.name}</div>
              </div>
            </div>

            <div style={{ fontSize: '0.8rem', fontFamily: 'var(--font-mono)', color: 'var(--text-secondary)' }}>
              {g.role}
            </div>

            <p style={{ fontSize: '0.85rem', color: 'var(--text-secondary)', lineHeight: 1.5, margin: 0 }}>
              {g.desc}
            </p>
          </div>
        ))}
      </div>
    </div>
  );
};
