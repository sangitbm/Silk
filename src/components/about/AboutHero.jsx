import React, { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import HeroBackgroundSlider from "../common/HeroBackgroundSlider";

const API_BASE = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

const DEFAULTS = {
  title: "About Us",
  hero_tagline_left: "Clean Energy",
  hero_tagline_right: "For a Brighter Nepal",
  hero_subtitle: "Harnessing Nepal's rivers for a cleaner, stronger and brighter tomorrow.",
  side_tagline: "Rivers\nPeople\nProgress",
  hero_project_name: "Luja Khola",
  hero_project_label: "Hydropower Project",
  hero_project_location: "Solukhumbu",
  hero_background_image: null,
};

const AboutHero = () => {
  const [hero, setHero] = useState(DEFAULTS);

  useEffect(() => {
    Promise.allSettled([
      fetch(`${API_BASE}/api/about/company/`).then((res) => (res.ok ? res.json() : null)),
      fetch(`${API_BASE}/api/hero-header/?page=about`).then((res) => (res.ok ? res.json() : null)),
    ])
      .then(([companyRes, headerRes]) => {
        const company = companyRes.status === "fulfilled" ? companyRes.value : null;
        const header = headerRes.status === "fulfilled" ? headerRes.value : null;

        if (!company && !header) return;

        setHero({
          title: header?.title || DEFAULTS.title,
          hero_tagline_left:
            company?.hero_tagline_left || header?.tagline_left || DEFAULTS.hero_tagline_left,
          hero_tagline_right:
            company?.hero_tagline_right || header?.tagline_right || DEFAULTS.hero_tagline_right,
          hero_subtitle:
            company?.hero_subtitle || header?.subtitle || DEFAULTS.hero_subtitle,
          side_tagline: header?.side_tagline || DEFAULTS.side_tagline,
          hero_project_name:
            company?.hero_project_name || DEFAULTS.hero_project_name,
          hero_project_label:
            company?.hero_project_label || DEFAULTS.hero_project_label,
          hero_project_location:
            company?.hero_project_location || DEFAULTS.hero_project_location,
          hero_background_image: company?.hero_background_image || null,
        });
      })
      .catch((err) => console.error("AboutHero fetch error:", err));
  }, []);

  const sideLines = (hero.side_tagline || DEFAULTS.side_tagline)
    .split(/[\r\n]+/)
    .map((line) => line.trim())
    .filter(Boolean);

  return (
    <section className="relative w-full h-[280px] sm:h-[320px] lg:h-[400px] overflow-hidden flex items-center bg-[#0A1929]">
      <HeroBackgroundSlider
        page="about"
        defaultImages={
          hero.hero_background_image
            ? [hero.hero_background_image]
            : [
                "https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?q=80&w=2070&auto=format&fit=crop",
              ]
        }
        overlayGradient="bg-gradient-to-r from-[#0A1929] via-[#0A1929]/90 to-transparent"
      />

      <div className="container mx-auto px-4 lg:px-8 relative z-10 h-full flex flex-col justify-center">
        <div className="flex justify-between items-center h-full">
          <div className="max-w-2xl text-white flex flex-col justify-center h-full">
            <div className="flex items-center gap-4 mb-2">
              <span className="text-[10px] font-bold tracking-[0.2em] text-[#91C73A] uppercase">
                {hero.hero_tagline_left}
              </span>
              <span className="w-8 h-px bg-white/40" />
              <span className="text-[10px] font-bold tracking-[0.2em] text-white uppercase">
                {hero.hero_tagline_right}
              </span>
            </div>

            <div className="flex items-center gap-2 text-xs text-gray-400 mb-4 font-medium tracking-wide">
              <Link to="/" className="hover:text-white transition-colors">Home</Link>
              <span className="text-gray-500">/</span>
              <span className="text-white">{hero.title}</span>
            </div>

            <h1 className="text-3xl sm:text-4xl lg:text-6xl xl:text-7xl font-serif font-bold mb-4 tracking-tight">
              {hero.title}
            </h1>

            <p className="text-sm lg:text-base text-gray-300 max-w-md leading-relaxed font-light whitespace-pre-line">
              {hero.hero_subtitle}
            </p>
          </div>

          <div className="hidden lg:flex flex-col items-end justify-between h-full py-10 text-white">
            <div
              className="flex gap-4 text-[10px] tracking-[0.2em] font-semibold text-gray-300 uppercase"
              style={{ writingMode: "vertical-rl", transform: "rotate(180deg)" }}
            >
              {sideLines.map((line, idx) => (
                <span key={idx}>{line}</span>
              ))}
            </div>

            <div className="text-right text-[10px] tracking-[0.15em] font-semibold text-gray-300 uppercase leading-relaxed">
              {hero.hero_project_name}<br />
              {hero.hero_project_label}<br />
              {hero.hero_project_location}
            </div>
          </div>
        </div>
      </div>
    </section>
  );
};

export default AboutHero;
