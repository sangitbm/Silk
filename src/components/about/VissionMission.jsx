import React, { useEffect, useState } from "react";

const API_BASE = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

const VisionMission = () => {
  const [data, setData] = useState(null);

  useEffect(() => {
    fetch(`${API_BASE}/api/about/company/`)
      .then((res) => (res.ok ? res.json() : Promise.reject(res)))
      .then((json) => setData(json))
      .catch((err) => console.error("Vision/Mission error:", err));
  }, []);

  return (
    <section id="vision-mission" className="scroll-mt-24">
      <h2 className="text-3xl font-serif text-brand-maroon mb-6 inline-block border-b-2 border-brand-green pb-1">
        Vision & Mission
      </h2>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        
        {/* Vision Card */}
        <div className="bg-brand-lightGray p-6 rounded-lg border-l-4 border-brand-maroon">
          <h3 className="text-lg font-semibold text-gray-800 mb-3">
            {data?.vision_title || "Our Vision"}
          </h3>
          <p className="text-sm text-gray-600 leading-relaxed">
            {data?.vision_text ||
              "To become a premier renewable energy company in Nepal, driving the nation’s transition toward a clean, sustainable, and energy-independent future."}
          </p>
        </div>

        {/* Mission Card */}
        <div className="bg-brand-lightGray p-6 rounded-lg border-l-4 border-brand-olive">
          <h3 className="text-lg font-semibold text-gray-800 mb-3">
            {data?.mission_title || "Our Mission"}
          </h3>
          <p className="text-sm text-gray-600 leading-relaxed">
            {data?.mission_text ||
              "To harness Nepal's abundant water resources responsibly through engineering excellence, protecting biodiversity and generating enduring value for our communities and shareholders."}
          </p>
        </div>
      </div>
    </section>
  );
};

export default VisionMission;