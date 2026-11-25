import React, { useEffect, useState } from 'react';
import HeroBackgroundSlider from '../common/HeroBackgroundSlider';

const DEFAULT_HERO = {
  title: 'Sustainability\nat Silk Power.',
  subtitle: 'Healthy rivers. Thriving communities.\nA brighter Nepal.',
  tagline: 'PEOPLE  NATURE  PROGRESS &',
  side_tagline: 'CLEAN\nENERGY\nSTRONGER\nNEPAL',
  background_image: 'https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?q=80&w=2070&auto=format&fit=crop',
};

const SustainabilityHero = () => {
  const [hero, setHero] = useState(DEFAULT_HERO);

  useEffect(() => {
    fetch('http://127.0.0.1:8000/api/sustainability/hero/')
      .then((res) => {
        if (!res.ok) throw new Error('Failed to load sustainability hero');
        return res.json();
      })
      .then((data) => {
        if (data) {
          setHero({
            title: data.title || DEFAULT_HERO.title,
            subtitle: data.subtitle || DEFAULT_HERO.subtitle,
            tagline: data.tagline || DEFAULT_HERO.tagline,
            side_tagline: data.side_tagline || DEFAULT_HERO.side_tagline,
            background_image: data.background_image || DEFAULT_HERO.background_image,
          });
        }
      })
      .catch((err) => {
        console.error('Sustainability hero fetch error:', err);
      });
  }, []);

  const sideTaglineLines = (hero.side_tagline || 'CLEAN\nENERGY\nSTRONGER\nNEPAL')
    .split(/[\n\s]+/)
    .filter(Boolean);

  return (
    <section className="relative overflow-hidden min-h-[250px] bg-[#1c3a24]">
      {/* Background Image Slider */}
      <HeroBackgroundSlider
        page="sustainability"
        defaultImages={[
          hero.background_image || "https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?q=80&w=2070&auto=format&fit=crop"
        ]}
        overlayGradient="bg-gradient-to-r from-[#0f2a17]/95 via-[#0f2a17]/70 to-[#0f2a17]/40"
      />

      <div className="relative z-10 px-4 sm:px-8 md:px-14 py-10 max-w-3xl">
        <div className="flex items-center gap-3 text-white/85 text-[10px] tracking-[0.22em] mb-5 uppercase">
          <span>{hero.tagline}</span>
          <span className="w-10 h-px bg-[#9ADB6B]" />
        </div>
        <h1 className="font-serif text-white text-3xl sm:text-4xl md:text-[56px] leading-[1.05] font-semibold mb-4 whitespace-pre-line">
          {hero.title}
        </h1>
        <p className="text-white text-[17px] leading-snug mb-5 whitespace-pre-line">
          {hero.subtitle}
        </p>
        <a
          href="#commitment"
          className="inline-flex items-center gap-2 bg-[#9ADB6B] hover:bg-[#8ad05a] text-[#123018] text-xs font-semibold px-6 py-3 rounded-full transition-colors"
        >
          Our Commitment
          <svg className="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M14 5l7 7m0 0l-7 7m7-7H3" />
          </svg>
        </a>
      </div>

      <div className="hidden md:block absolute right-8 top-9 z-10 border-l border-white/60 pl-3 text-white text-[10px] tracking-[0.2em] leading-[1.7]">
        {sideTaglineLines.map((word, i) => (
          <React.Fragment key={i}>
            {word}
            {i < sideTaglineLines.length - 1 && <br />}
          </React.Fragment>
        ))}
      </div>
    </section>
  );
};

export default SustainabilityHero;