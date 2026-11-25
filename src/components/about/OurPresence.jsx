import React, { useEffect, useState } from "react";

const API_BASE = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

const OurPresence = () => {
  const [settings, setSettings] = useState({
    registered_office: "Madhyapur Thimi Municipality, Ward No. 3, Bhaktapur, Nepal",
    project_site: "Khumbu-Pasang Lhamu Rural Municipality, Solukhumbu District, Nepal",
  });

  useEffect(() => {
    fetch(`${API_BASE}/api/site-settings/`)
      .then((res) => (res.ok ? res.json() : Promise.reject(res)))
      .then((json) => {
        if (json) setSettings(json);
      })
      .catch((err) => console.error("OurPresence error:", err));
  }, []);

  return (
    <section id="our-presence" className="scroll-mt-24">
      <h2 className="text-3xl font-serif text-brand-maroon mb-6 inline-block border-b-2 border-brand-green pb-1">
        Our Presence
      </h2>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        {/* Head Office */}
        <div className="border border-gray-200 p-6 rounded-lg bg-white shadow-sm">
          <span className="text-[10px] uppercase tracking-wider text-brand-olive font-bold">
            Registered Office
          </span>
          <h3 className="text-base font-semibold text-gray-800 mt-1 mb-2">
            Corporate Headquarters
          </h3>
          <p className="text-xs text-gray-600 leading-relaxed whitespace-pre-line">
            {settings.registered_office}
          </p>
        </div>

        {/* Project Site */}
        <div className="border border-gray-200 p-6 rounded-lg bg-white shadow-sm">
          <span className="text-[10px] uppercase tracking-wider text-brand-maroon font-bold">
            Project Site
          </span>
          <h3 className="text-base font-semibold text-gray-800 mt-1 mb-2">
            Luja Khola Hydropower (24.8 MW)
          </h3>
          <p className="text-xs text-gray-600 leading-relaxed whitespace-pre-line">
            {settings.project_site}
          </p>
        </div>
      </div>
    </section>
  );
};

export default OurPresence;