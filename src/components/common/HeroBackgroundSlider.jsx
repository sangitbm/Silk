import React, { useState, useEffect } from 'react';

const API_BASE = import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000';

/**
 * Reusable Hero Background Slider with smooth crossfade transitions.
 * Background photos transition seamlessly while hero text, breadcrumbs, and CTAs stay steady on top.
 *
 * @param {string} page - Page identifier (e.g. 'home', 'about', 'projects', 'business', 'sustainability', 'investor', 'notices', 'media', 'contact')
 * @param {string[]} defaultImages - Fallback image URLs if backend returns no active slides
 * @param {string} [overlayGradient] - Optional custom CSS classes for the overlay gradient
 * @param {number} [interval=5500] - Duration per slide in milliseconds
 * @param {boolean} [showIndicators=true] - Whether to show slide indicator pills
 */
const HeroBackgroundSlider = ({
  page,
  defaultImages = [],
  overlayGradient,
  interval = 5500,
  showIndicators = true,
}) => {
  const [slides, setSlides] = useState([]);
  const [currentIndex, setCurrentIndex] = useState(0);

  // Normalize fallback images to object format
  const fallbackSlides = defaultImages.map((url, i) => ({
    id: `fallback-${i}`,
    resolved_image: url,
    title: '',
  }));

  useEffect(() => {
    let isMounted = true;
    if (!page) return;

    fetch(`${API_BASE}/api/hero-slides/?page=${encodeURIComponent(page)}`)
      .then((res) => (res.ok ? res.json() : []))
      .then((data) => {
        if (!isMounted) return;
        if (Array.isArray(data) && data.length > 0) {
          const valid = data
            .map((s) => ({
              ...s,
              resolved_image: s.resolved_image || s.image_url,
            }))
            .filter((s) => s.resolved_image);
          if (valid.length > 0) {
            setSlides(valid);
          }
        }
      })
      .catch((err) => {
        console.warn(`Hero slides fetch failed for page "${page}":`, err);
      });

    return () => {
      isMounted = false;
    };
  }, [page]);

  const activeSlides = slides.length > 0 ? slides : fallbackSlides;

  // Auto-advance crossfade interval
  useEffect(() => {
    if (activeSlides.length <= 1) return;

    const timer = setInterval(() => {
      setCurrentIndex((prev) => (prev + 1) % activeSlides.length);
    }, interval);

    return () => clearInterval(timer);
  }, [activeSlides.length, interval]);

  if (activeSlides.length === 0) {
    return (
      <div className="absolute inset-0 bg-[#0A1929] pointer-events-none" aria-hidden="true" />
    );
  }

  const defaultOverlay =
    'bg-gradient-to-r from-[#0A1929] via-[#0A1929]/80 to-[#0A1929]/40';

  return (
    <div className="absolute inset-0 overflow-hidden pointer-events-none select-none z-0" aria-hidden="true">
      {/* Slide Images with crossfade opacity */}
      {activeSlides.map((slide, index) => {
        const isActive = index === currentIndex;
        return (
          <div
            key={slide.id || index}
            className={`absolute inset-0 bg-cover bg-center transition-opacity duration-1000 ease-in-out ${
              isActive ? 'opacity-100 scale-100' : 'opacity-0 scale-105'
            }`}
            style={{
              backgroundImage: `url('${slide.resolved_image}')`,
              transitionProperty: 'opacity, transform',
              transitionDuration: '1200ms',
            }}
          />
        );
      })}

      {/* Primary Gradient Overlay for text contrast */}
      <div className={`absolute inset-0 ${overlayGradient || defaultOverlay}`} />

      {/* Secondary Bottom Vignette */}
      <div className="absolute inset-x-0 bottom-0 h-24 bg-gradient-to-t from-[#0A1929] to-transparent opacity-80" />

      {/* Slide Indicator Dots (interactive if more than 1 slide) */}
      {showIndicators && activeSlides.length > 1 && (
        <div className="absolute bottom-4 right-6 z-20 flex items-center gap-2 pointer-events-auto">
          {activeSlides.map((_, dotIdx) => (
            <button
              key={dotIdx}
              type="button"
              onClick={() => setCurrentIndex(dotIdx)}
              className={`transition-all duration-300 rounded-full h-1.5 ${
                dotIdx === currentIndex
                  ? 'w-6 bg-white shadow-sm'
                  : 'w-1.5 bg-white/40 hover:bg-white/70'
              }`}
              aria-label={`Go to slide ${dotIdx + 1}`}
            />
          ))}
        </div>
      )}
    </div>
  );
};

export default HeroBackgroundSlider;
