import React, { useEffect, useState } from 'react';

const ProjectsHero = () => {
  const [hero, setHero] = useState({
    title: 'Our Projects',
    subtitle: 'Developing sustainable hydropower\nfor a stronger Nepal.',
    background_image: 'https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?q=80&w=2070&auto=format&fit=crop',
    tagline: 'Clean Energy Brighter Nepal',
  });

  useEffect(() => {
    const fetchHero = async () => {
      try {
        const response = await fetch('http://127.0.0.1:8000/api/projects/hero/');
        if (response.ok) {
          const data = await response.json();
          setHero((prev) => ({
            title: data.title || prev.title,
            subtitle: data.subtitle || prev.subtitle,
            background_image: data.background_image || prev.background_image,
            tagline: data.tagline || prev.tagline,
          }));
        }
      } catch (err) {
        // Fallback to initial state gracefully
      }
    };
    fetchHero();
  }, []);

  const taglineWords = hero.tagline ? hero.tagline.split(' ') : ['Clean', 'Energy', 'Brighter', 'Nepal'];

  return (
    <section className="relative w-full h-[350px] lg:h-[400px] overflow-hidden flex items-center bg-[#0A1929]">
      {/* Background Image */}
      <div 
        className="absolute inset-0 bg-cover bg-center bg-no-repeat transition-all duration-700"
        style={{ 
          backgroundImage: `url('${hero.background_image}')`
        }}
      ></div>
      
      {/* Dark Blue Gradient Overlay */}
      <div className="absolute inset-0 bg-gradient-to-r from-[#0A1929] via-[#0A1929]/80 to-transparent"></div>

      <div className="container mx-auto px-4 lg:px-8 relative z-10 h-full flex justify-between items-center">
        <div className="max-w-2xl text-white flex flex-col justify-center h-full pt-8">
          
          {/* Breadcrumbs */}
          <div className="flex items-center gap-2 text-xs text-gray-300 mb-6 font-medium tracking-wide">
            <a href="/" className="hover:text-white transition-colors">Home</a>
            <span className="text-gray-400">/</span>
            <span className="text-white">Projects</span>
          </div>

          {/* Main Title */}
          <h1 className="text-5xl lg:text-7xl font-serif font-bold mb-4 tracking-tight">{hero.title}</h1>
          
          {/* Subtitle */}
          <p className="text-sm lg:text-base text-gray-200 max-w-md leading-relaxed font-light whitespace-pre-line">
            {hero.subtitle}
          </p>
        </div>

        {/* Right Side Vertical Text */}
        <div className="hidden lg:flex flex-col items-end justify-center h-full text-white">
          <div 
            className="flex flex-col gap-1 text-[10px] tracking-[0.2em] font-bold text-white uppercase leading-tight" 
            style={{ writingMode: 'vertical-rl', transform: 'rotate(180deg)' }}
          >
            {taglineWords.map((word, idx) => (
              <span key={idx}>{word}</span>
            ))}
          </div>
        </div>
      </div>
    </section>
  );
};

export default ProjectsHero;
