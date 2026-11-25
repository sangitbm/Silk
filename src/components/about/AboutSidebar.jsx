import React, { useEffect, useState } from 'react';

const links = [
  { name: 'Who We Are', id: 'who-we-are' },
  { name: 'Founding Principles', id: 'founding-principles' },
  { name: 'Vision & Mission', id: 'vision-mission' },
  { name: 'Our History', id: 'our-history' },
  { name: 'Board of Directors', id: 'board-of-directors' },
  { name: 'Leadership', id: 'leadership' },
  { name: 'Ownership', id: 'ownership' },
  { name: 'Governance', id: 'governance' },
  { name: 'Our Presence', id: 'our-presence' },
];

const AboutSidebar = () => {
  const [activeSection, setActiveSection] = useState('who-we-are');
  const [mobileOpen, setMobileOpen] = useState(false);

  useEffect(() => {
    const handleScroll = () => {
      const scrollPos = window.scrollY + 200;
      for (let i = links.length - 1; i >= 0; i--) {
        const el = document.getElementById(links[i].id);
        if (el && el.offsetTop <= scrollPos) {
          setActiveSection(links[i].id);
          break;
        }
      }
    };

    window.addEventListener('scroll', handleScroll, { passive: true });
    handleScroll();
    return () => window.removeEventListener('scroll', handleScroll);
  }, []);

  const activeLabel = links.find(l => l.id === activeSection)?.name || 'Navigate';

  return (
    <div className="w-full lg:w-64 flex-shrink-0 lg:sticky lg:top-24">
      {/* Mobile toggle button */}
      <button
        className="lg:hidden w-full flex justify-between items-center px-4 py-3 bg-brand-lightGray border border-gray-200 rounded-lg text-sm font-semibold text-brand-maroon mb-2"
        onClick={() => setMobileOpen(o => !o)}
      >
        <span>{activeLabel}</span>
        <svg className={`w-4 h-4 transition-transform ${mobileOpen ? 'rotate-180' : ''}`} fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M19 9l-7 7-7-7" />
        </svg>
      </button>

      {/* Nav links — always visible on lg, toggle on mobile */}
      <ul className={`flex flex-col space-y-1 ${mobileOpen ? 'block' : 'hidden'} lg:block`}>
        {links.map((link) => {
          const isActive = activeSection === link.id;
          return (
            <li key={link.id}>
              <a
                href={`#${link.id}`}
                onClick={() => { setActiveSection(link.id); setMobileOpen(false); }}
                className={`block px-4 py-3 text-sm transition-colors border-l-2 ${
                  isActive
                    ? 'border-brand-maroon bg-brand-lightGray text-brand-maroon font-semibold'
                    : 'border-transparent text-gray-600 hover:text-brand-maroon hover:bg-gray-50'
                }`}
              >
                {link.name}
              </a>
            </li>
          );
        })}
      </ul>
    </div>
  );
};

export default AboutSidebar;