import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import HeroBackgroundSlider from '../common/HeroBackgroundSlider';

const API_BASE = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

const NoticesHero = () => {
  const [header, setHeader] = useState({
    title: "Notices & Announcements",
    subtitle: "Official statutory filings, corporate announcements, annual general meeting circulars, and public procurement tenders.",
    tagline_left: "Regulatory & Corporate",
    tagline_right: "Silk Power Limited",
    side_tagline: "Transparency\nGovernance\nIntegrity",
  });

  useEffect(() => {
    fetch(`${API_BASE}/api/hero-header/?page=notices`)
      .then((res) => (res.ok ? res.json() : null))
      .then((data) => {
        if (data && (data.title || data.subtitle || data.tagline_left || data.tagline_right || data.side_tagline)) {
          setHeader({
            title: data.title || "Notices & Announcements",
            subtitle: data.subtitle || "Official statutory filings, corporate announcements, annual general meeting circulars, and public procurement tenders.",
            tagline_left: data.tagline_left || "Regulatory & Corporate",
            tagline_right: data.tagline_right || "Silk Power Limited",
            side_tagline: data.side_tagline || "Transparency\nGovernance\nIntegrity",
          });
        }
      })
      .catch((err) => console.error("NoticesHero header error:", err));
  }, []);

  const sideLines = (header.side_tagline || "Transparency\nGovernance\nIntegrity")
    .split(/\r?\n/)
    .map((line) => line.trim())
    .filter(Boolean);

  return (
    <section className="relative w-full h-[320px] lg:h-[380px] overflow-hidden flex items-center bg-[#0A1929]">
      {/* Background Image Slider */}
      <HeroBackgroundSlider
        page="notices"
        defaultImages={[
          "https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?q=80&w=2070&auto=format&fit=crop",
          "https://images.unsplash.com/photo-1544256718-3bcf237f3974?q=80&w=2070&auto=format&fit=crop"
        ]}
        overlayGradient="bg-gradient-to-r from-[#0A1929] via-[#0A1929]/85 to-[#7A1230]/40"
      />

      <div className="container mx-auto px-4 lg:px-8 relative z-10 h-full flex justify-between items-center">
        
        {/* LEFT SIDE CONTENT */}
        <div className="max-w-2xl text-white flex flex-col justify-center h-full pt-6">
          
          {/* Top Tagline */}
          <div className="flex items-center gap-4 mb-2">
            <span className="text-[10px] font-bold tracking-[0.2em] text-[#91C73A] uppercase">
              {header.tagline_left}
            </span>
            <span className="w-8 h-px bg-white/40"></span>
            <span className="text-[10px] font-bold tracking-[0.2em] text-white uppercase">
              {header.tagline_right}
            </span>
          </div>

          {/* Breadcrumbs */}
          <div className="flex items-center gap-2 text-xs text-gray-300 mb-4 font-medium tracking-wide">
            <Link to="/" className="hover:text-white transition-colors">Home</Link>
            <span className="text-gray-400">/</span>
            <span className="text-white">Notices</span>
          </div>

          {/* Main Title */}
          <h1 className="text-4xl sm:text-5xl lg:text-6xl font-serif font-bold mb-3 tracking-tight">
            {header.title}
          </h1>
          
          {/* Green Underline */}
          <div className="w-16 h-1 bg-[#91C73A] mb-4"></div>
          
          {/* Subtitle */}
          <p className="text-sm lg:text-base text-gray-200 max-w-lg leading-relaxed font-light whitespace-pre-line">
            {header.subtitle}
          </p>
        </div>

        {/* RIGHT SIDE VERTICAL TEXT */}
        <div className="hidden lg:flex flex-col items-end justify-center h-full text-white opacity-80">
          <div 
            className="flex flex-col gap-1 text-[10px] tracking-[0.25em] font-bold uppercase leading-tight" 
            style={{ writingMode: 'vertical-rl', transform: 'rotate(180deg)' }}
          >
            {sideLines.map((line, idx) => (
              <span key={idx}>{line}</span>
            ))}
          </div>
        </div>

      </div>
    </section>
  );
};

export default NoticesHero;
