import React, { useEffect, useState } from "react";

const API_BASE = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

const Ownership = () => {
  const [company, setCompany] = useState(null);

  useEffect(() => {
    fetch(`${API_BASE}/api/about/company/`)
      .then((res) => (res.ok ? res.json() : Promise.reject(res)))
      .then((json) => setCompany(json))
      .catch((err) => console.error("Ownership error:", err));
  }, []);

  return (
    <section id="ownership" className="scroll-mt-24">
      <h2 className="text-3xl font-serif text-brand-maroon mb-6 inline-block border-b-2 border-brand-green pb-1">
        Ownership Structure
      </h2>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-8 items-center bg-brand-lightGray p-6 rounded-lg">
        <div>
          <p className="text-sm text-gray-600 leading-relaxed mb-4">
            {company?.ownership_description ||
              "Silk Power Limited is founded on broad-based ownership, aligning promoters, institutional partners, and public shareholders."}
          </p>
          <p className="text-xs text-gray-500 leading-relaxed">
            In compliance with national regulations, a portion of equity is reserved for local residents affected by the project area and the general public.
          </p>
        </div>

        <div className="flex gap-4">
          <div className="flex-1 bg-white p-4 rounded text-center shadow-sm border border-gray-100">
            <span className="text-2xl font-bold text-brand-maroon">
              {company ? `${company.ownership_promoter_percent}%` : "80%"}
            </span>
            <p className="text-xs text-gray-500 font-medium mt-1">Promoter Group</p>
          </div>
          <div className="flex-1 bg-white p-4 rounded text-center shadow-sm border border-gray-100">
            <span className="text-2xl font-bold text-brand-olive">
              {company ? `${company.ownership_public_percent}%` : "20%"}
            </span>
            <p className="text-xs text-gray-500 font-medium mt-1">General Public & Locals</p>
          </div>
        </div>
      </div>
    </section>
  );
};

export default Ownership;