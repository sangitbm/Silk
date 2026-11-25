import React, { useEffect, useState } from 'react';
import HeroBackgroundSlider from '../common/HeroBackgroundSlider';

const API_BASE = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

const InvestorHero = () => {
  const [header, setHeader] = useState({
    title: "Investor Relations",
    subtitle: "Building long-term value\nfor a sustainable tomorrow.",
    side_tagline: "Clean\nEnergy\nStronger\nNepal",
  });

  useEffect(() => {
    fetch(`${API_BASE}/api/hero-header/?page=investor`)
      .then((res) => (res.ok ? res.json() : null))
      .then((data) => {
        if (data && data.title) {
          setHeader({
            title: data.title || "Investor Relations",
            subtitle: data.subtitle || "Building long-term value\nfor a sustainable tomorrow.",
            side_tagline: data.side_tagline || "Clean\nEnergy\nStronger\nNepal",
          });
        }
      })
      .catch((err) => console.error("InvestorHero header error:", err));
  }, []);

  const sideWords = header.side_tagline
    ? header.side_tagline.split(/[\n\r]+/).filter(Boolean)
    : ["Clean", "Energy", "Stronger", "Nepal"];

  return (
    <section className="relative w-full h-[260px] sm:h-[300px] overflow-hidden flex items-center bg-[#0A1929]">
      {/* Background Image Slider */}
      <HeroBackgroundSlider
        page="investor"
        defaultImages={[
          "https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?q=80&w=2070&auto=format&fit=crop",
          "https://images.unsplash.com/photo-1544256718-3bcf237f3974?q=80&w=2070&auto=format&fit=crop"
        ]}
        overlayGradient="bg-gradient-to-r from-[#0A1929] via-[#0A1929]/85 to-transparent"
      />

      <div className="container mx-auto px-4 lg:px-8 relative z-10 h-full flex justify-between items-center">
        <div className="max-w-2xl text-white flex flex-col justify-center h-full pt-8">
          
          {/* Breadcrumbs */}
          <div className="flex items-center gap-2 text-xs text-gray-300 mb-4 font-medium tracking-wide">
            <a href="#home" className="hover:text-white transition-colors">Home</a>
            <span className="text-gray-400">/</span>
            <span className="text-white">Investor Relations</span>
          </div>

          {/* Main Title */}
          <h1 className="text-3xl sm:text-4xl lg:text-5xl xl:text-6xl font-serif font-bold mb-3 tracking-tight">{header.title}</h1>
          
          {/* Green Underline */}
          <div className="w-16 h-1 bg-[#91C73A] mb-4"></div>
          
          {/* Subtitle */}
          <p className="text-sm lg:text-base text-gray-200 max-w-md leading-relaxed font-light whitespace-pre-line">
            {header.subtitle}
          </p>
        </div>

        {/* Right Side Vertical Text */}
        <div className="hidden lg:flex flex-col items-end justify-center h-full text-white opacity-80">
          <div 
            className="flex flex-col gap-1 text-[10px] tracking-[0.2em] font-bold uppercase leading-tight" 
            style={{ writingMode: 'vertical-rl', transform: 'rotate(180deg)' }}
          >
            {sideWords.map((word, idx) => (
              <span key={idx}>{word}</span>
            ))}
          </div>
        </div>
      </div>
    </section>
  );
};

export default InvestorHero;
