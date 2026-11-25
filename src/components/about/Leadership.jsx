import React, { useEffect, useState } from "react";

const API_BASE = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

const DEFAULT_LEADERS = [
  { title: "Executive Management", desc: "Overseeing daily strategic operations, project development, and financial planning." },
  { title: "Technical & Engineering Team", desc: "Expert hydropower engineers ensuring highest standards in construction, hydrology, and safety." },
  { title: "Environmental & Social Liaison", desc: "Working directly with the Khumbu-Pasang Lhamu community and environmental authorities." },
];

const Leadership = () => {
  const [leaders, setLeaders] = useState(DEFAULT_LEADERS);

  useEffect(() => {
    fetch(`${API_BASE}/api/about/leadership/`)
      .then((res) => (res.ok ? res.json() : Promise.reject(res)))
      .then((json) => {
        if (Array.isArray(json) && json.length > 0) {
          setLeaders(json);
        }
      })
      .catch((err) => console.error("Leadership error:", err));
  }, []);

  return (
    <section id="leadership" className="scroll-mt-24">
      <h2 className="text-3xl font-serif text-brand-maroon mb-6 inline-block border-b-2 border-brand-green pb-1">
        Leadership & Management
      </h2>

      <p className="text-sm text-gray-600 leading-relaxed mb-6">
        Our management team brings decades of combined experience in Nepal’s hydropower sector, project financing, and engineering execution.
      </p>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        {leaders.map((leader, index) => (
          <div key={leader.id || index} className="bg-white border border-gray-100 p-5 rounded-lg shadow-sm">
            <h3 className="text-base font-semibold text-gray-800 mb-2">{leader.title}</h3>
            <p className="text-xs text-gray-500 leading-relaxed">{leader.desc || leader.description}</p>
          </div>
        ))}
      </div>
    </section>
  );
};

export default Leadership;