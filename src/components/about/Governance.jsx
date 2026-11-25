import React, { useEffect, useState } from "react";

const API_BASE = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

const DEFAULT_PILLARS = [
  { title: "Regulatory Compliance", desc: "Fully compliant with Nepal Electricity Authority (NEA) and Department of Electricity Development (DOED) norms." },
  { title: "Audit & Accountability", desc: "Regular statutory audits and transparent financial disclosures following SEBON guidelines." },
  { title: "ESG Commitment", desc: "Rigorous environmental, social, and governance standards in all construction activities." },
];

const Governance = () => {
  const [pillars, setPillars] = useState(DEFAULT_PILLARS);

  useEffect(() => {
    fetch(`${API_BASE}/api/about/governance/`)
      .then((res) => (res.ok ? res.json() : Promise.reject(res)))
      .then((json) => {
        if (Array.isArray(json) && json.length > 0) {
          setPillars(json);
        }
      })
      .catch((err) => console.error("Governance error:", err));
  }, []);

  return (
    <section id="governance" className="scroll-mt-24">
      <h2 className="text-3xl font-serif text-brand-maroon mb-6 inline-block border-b-2 border-brand-green pb-1">
        Governance
      </h2>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        {pillars.map((pillar, index) => (
          <div key={pillar.id || index} className="bg-brand-lightGray p-5 rounded-lg">
            <h3 className="text-sm font-semibold text-gray-800 mb-2">{pillar.title}</h3>
            <p className="text-xs text-gray-500 leading-relaxed">{pillar.desc || pillar.description}</p>
          </div>
        ))}
      </div>
    </section>
  );
};

export default Governance;