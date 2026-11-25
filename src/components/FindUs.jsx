import React, { useEffect, useState } from "react";
import NepalMap from "./NepalMap";

const FindUs = () => {
  const [siteSettings, setSiteSettings] = useState(null);

  useEffect(() => {
    const fetchSiteSettings = async () => {
      try {
        const response = await fetch(
          "http://127.0.0.1:8000/api/site-settings/"
        );

        if (!response.ok) {
          throw new Error("Failed to load site settings");
        }

        const data = await response.json();
        setSiteSettings(data);
      } catch (error) {
        console.error("Find Us error:", error);
      }
    };

    fetchSiteSettings();
  }, []);

  return (
    <section className="bg-[#F5F7F2] py-16 lg:py-20">
      <div className="container mx-auto px-4 lg:px-8">
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-12 lg:gap-20 items-center">

          {/* LEFT SIDE */}
          <div>
            <span className="text-xs font-bold tracking-[0.2em] uppercase text-brand-olive">
              Find Us
            </span>

            <h2 className="text-3xl lg:text-4xl font-serif text-brand-maroon mt-3 mb-8">
              Where We Work
            </h2>

            <div className="space-y-8">

              {/* Registered Office */}
              <div className="flex gap-4">
                <div className="w-10 h-10 rounded-full bg-white shadow-sm flex items-center justify-center text-brand-olive flex-shrink-0">
                  <svg
                    className="w-5 h-5"
                    fill="none"
                    stroke="currentColor"
                    viewBox="0 0 24 24"
                  >
                    <path
                      strokeLinecap="round"
                      strokeLinejoin="round"
                      strokeWidth="2"
                      d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z"
                    />
                    <path
                      strokeLinecap="round"
                      strokeLinejoin="round"
                      strokeWidth="2"
                      d="M15 11a3 3 0 11-6 0 3 3 0 016 0z"
                    />
                  </svg>
                </div>

                <div>
                  <h3 className="text-brand-maroon font-bold mb-1">
                    Registered Office
                  </h3>

                  <p className="text-sm text-gray-600 leading-relaxed">
                    {siteSettings?.registered_office ||
                      "Madhyapur Thimi Municipality, Ward No. 3, Bhaktapur, Nepal"}
                  </p>
                </div>
              </div>

              {/* Project Site */}
              <div className="flex gap-4">
                <div className="w-10 h-10 rounded-full bg-white shadow-sm flex items-center justify-center text-brand-olive flex-shrink-0">
                  <svg
                    className="w-5 h-5"
                    fill="none"
                    stroke="currentColor"
                    viewBox="0 0 24 24"
                  >
                    <path
                      strokeLinecap="round"
                      strokeLinejoin="round"
                      strokeWidth="2"
                      d="M13 10V3L4 14h7v7l9-11h-7z"
                    />
                  </svg>
                </div>

                <div>
                  <h3 className="text-brand-maroon font-bold mb-1">
                    Project Site
                  </h3>

                  <p className="text-sm text-gray-600 leading-relaxed">
                    {siteSettings?.project_site ||
                      "Khumbu-Pasang Lhamu Rural Municipality, Solukhumbu District, Nepal"}
                  </p>
                </div>
              </div>

              {/* Contact & Inquiries */}
              <div className="flex gap-4">
                <div className="w-10 h-10 rounded-full bg-white shadow-sm flex items-center justify-center text-brand-olive flex-shrink-0">
                  <svg
                    className="w-5 h-5"
                    fill="none"
                    stroke="currentColor"
                    viewBox="0 0 24 24"
                  >
                    <path
                      strokeLinecap="round"
                      strokeLinejoin="round"
                      strokeWidth="2"
                      d="M3 5a2 2 0 012-2h3.28a1 1 0 01.948.684l1.498 4.493a1 1 0 01-.502 1.21l-2.257 1.13a11.042 11.042 0 005.516 5.516l1.13-2.257a1 1 0 011.21-.502l4.493 1.498a1 1 0 01.684.949V19a2 2 0 01-2 2h-1C9.716 21 3 14.284 3 6V5z"
                    />
                  </svg>
                </div>

                <div>
                  <h3 className="text-brand-maroon font-bold mb-1">
                    Contact &amp; Inquiries
                  </h3>

                  <p className="text-sm text-gray-600 leading-relaxed">
                    {siteSettings?.contact_number || "+977-1-6638120 / 6638121"}
                  </p>
                  {siteSettings?.contact_email && (
                    <p className="text-sm text-brand-olive mt-0.5">
                      <a href={`mailto:${siteSettings.contact_email}`} className="hover:underline">
                        {siteSettings.contact_email}
                      </a>
                    </p>
                  )}
                </div>
              </div>

            </div>        
          </div>

          {/* RIGHT SIDE - KEEP EXISTING MAP */}
          <div className="relative">
            <NepalMap />
          </div>

        </div>
      </div>
    </section>
  );
};

export default FindUs;