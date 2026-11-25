import React, { useEffect, useMemo, useState } from 'react';
import { Link, useLocation, useNavigate } from 'react-router-dom';
import Logo from './Logo';

const API_BASE = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

const navLinks = [
  { name: 'Home', path: '/' },
  { name: 'About Us', path: '/about' },
  { name: 'Our Business', path: '/business' },
  { name: 'Projects', path: '/projects' },
  { name: 'Sustainability', path: '/sustainability' },
  { name: 'Notices', path: '/notices' },
  { name: 'Media', path: '/media' },
  { name: 'Investor Relations', path: '/investor-relations' },
];

const NavbarButton = ({ ctaText, ctaUrl, className, onClick }) => {
  const targetUrl = (ctaUrl || '/contact').trim();
  const isExternal = /^https?:\/\//i.test(targetUrl);

  const arrowIcon = (
    <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M14 5l7 7m0 0l-7 7m7-7H3" />
    </svg>
  );

  if (isExternal) {
    return (
      <a
        href={targetUrl}
        target="_blank"
        rel="noopener noreferrer"
        onClick={onClick}
        className={className}
      >
        {ctaText}
        {arrowIcon}
      </a>
    );
  }

  return (
    <Link to={targetUrl} onClick={onClick} className={className}>
      {ctaText}
      {arrowIcon}
    </Link>
  );
};

const Navbar = () => {
  const location = useLocation();
  const navigate = useNavigate();
  const [isMobileMenuOpen, setIsMobileMenuOpen] = useState(false);
  const [navConfig, setNavConfig] = useState({
    showCta: true,
    ctaText: 'Contact Us',
    ctaUrl: '/contact',
    showSearch: true,
  });

  const [isSearchOpen, setIsSearchOpen] = useState(false);
  const [searchQuery, setSearchQuery] = useState('');
  const [dynamicItems, setDynamicItems] = useState([]);
  const [searchLoaded, setSearchLoaded] = useState(false);

  useEffect(() => {
    fetch(`${API_BASE}/api/site-settings/`)
      .then((res) => (res.ok ? res.json() : null))
      .then((data) => {
        if (!data) return;
        setNavConfig({
          showCta: data.show_navbar_cta !== undefined ? Boolean(data.show_navbar_cta) : true,
          ctaText: data.navbar_cta_text || 'Contact Us',
          ctaUrl: data.navbar_cta_url || '/contact',
          showSearch: data.show_navbar_search !== undefined ? Boolean(data.show_navbar_search) : true,
        });
      })
      .catch(() => {});
  }, []);

  useEffect(() => {
    if (!isSearchOpen || searchLoaded) return;

    Promise.allSettled([
      fetch(`${API_BASE}/api/projects/`).then((r) => (r.ok ? r.json() : [])),
      fetch(`${API_BASE}/api/notices/`).then((r) => (r.ok ? r.json() : [])),
      fetch(`${API_BASE}/api/media/articles/`).then((r) => (r.ok ? r.json() : [])),
    ]).then(([projRes, noticeRes, mediaRes]) => {
      const items = [];
      if (projRes.status === 'fulfilled' && Array.isArray(projRes.value)) {
        projRes.value.forEach((p) => {
          items.push({ name: p.name, category: 'Project', path: `/projects/${p.slug}` });
        });
      }
      if (noticeRes.status === 'fulfilled' && Array.isArray(noticeRes.value)) {
        noticeRes.value.forEach((n) => {
          items.push({ name: n.title, category: 'Notice', path: '/notices' });
        });
      }
      if (mediaRes.status === 'fulfilled' && Array.isArray(mediaRes.value)) {
        mediaRes.value.forEach((m) => {
          items.push({ name: m.title, category: 'Media', path: '/media' });
        });
      }
      setDynamicItems(items);
      setSearchLoaded(true);
    });
  }, [isSearchOpen, searchLoaded]);

  useEffect(() => {
    if (!isSearchOpen) return;
    const onKeyDown = (e) => {
      if (e.key === 'Escape') setIsSearchOpen(false);
    };
    window.addEventListener('keydown', onKeyDown);
    return () => window.removeEventListener('keydown', onKeyDown);
  }, [isSearchOpen]);

  const searchResults = useMemo(() => {
    const q = searchQuery.trim().toLowerCase();
    if (!q) return [];
    return dynamicItems
      .filter((item) => item.name?.toLowerCase().includes(q) || item.category.toLowerCase().includes(q))
      .slice(0, 10);
  }, [searchQuery, dynamicItems]);

  const handleMobileLinkClick = () => {
    setIsMobileMenuOpen(false);
  };

  const handleSelectSearch = (path) => {
    setIsSearchOpen(false);
    setSearchQuery('');
    navigate(path);
  };

  const showCtaButton = navConfig.showCta && Boolean(navConfig.ctaText?.trim());

  return (
    <header className="bg-white shadow-sm sticky top-0 z-[100] w-full">
      <div className="container mx-auto px-4 lg:px-8 h-20 flex items-center justify-between gap-3">
        {/* Logo Section */}
        <Link
          to="/"
          className="cursor-pointer shrink-0 flex items-center"
          onClick={handleMobileLinkClick}
        >
          <Logo className="w-[130px] h-[52px] sm:w-[150px] sm:h-[60px] md:w-[180px] md:h-[69px]" />
        </Link>

        {/* Desktop Navigation Links */}
        <nav className="hidden xl:flex items-center space-x-6">
          {navLinks.map((link, index) => {
            const isActive = location.pathname === link.path;

            return (
              <Link key={index} to={link.path} className="relative group cursor-pointer py-2">
                <span className={`text-sm font-medium ${isActive ? 'text-brand-maroon' : 'text-gray-600'} hover:text-brand-maroon transition-colors`}>
                  {link.name}
                </span>
                {isActive && (
                  <div className="absolute bottom-0 left-0 right-0 h-0.5 bg-brand-green"></div>
                )}
              </Link>
            );
          })}
        </nav>

        {/* Right Actions */}
        <div className="flex items-center gap-2 sm:gap-4 lg:gap-6 shrink-0">
          {showCtaButton && (
            <NavbarButton
              ctaText={navConfig.ctaText}
              ctaUrl={navConfig.ctaUrl}
              className="hidden sm:flex bg-brand-olive text-white px-5 py-2 rounded-full text-sm font-medium items-center gap-2 hover:bg-opacity-90 transition-all"
            />
          )}

          {navConfig.showSearch && (
            <button
              type="button"
              onClick={() => setIsSearchOpen(true)}
              aria-label="Open site search"
              className="text-brand-maroon hover:text-brand-green hidden sm:block cursor-pointer p-1"
            >
              <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
              </svg>
            </button>
          )}

          {/* Mobile Hamburger Menu Button */}
          <button
            type="button"
            aria-label="Toggle navigation menu"
            className="xl:hidden text-gray-700 hover:text-brand-maroon focus:outline-none"
            onClick={() => setIsMobileMenuOpen(!isMobileMenuOpen)}
          >
            {isMobileMenuOpen ? (
              <svg className="w-7 h-7" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M6 18L18 6M6 6l12 12" />
              </svg>
            ) : (
              <svg className="w-7 h-7" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M4 6h16M4 12h16M4 18h16" />
              </svg>
            )}
          </button>
        </div>
      </div>

      {/* Mobile Menu Dropdown */}
      {isMobileMenuOpen && (
        <div className="xl:hidden absolute top-20 left-0 w-full bg-white shadow-lg border-t border-gray-100 flex flex-col py-4 px-6 gap-4 max-h-[calc(100vh-80px)] overflow-y-auto">
          {navLinks.map((link, index) => {
            const isActive = location.pathname === link.path;
            return (
              <Link
                key={index}
                to={link.path}
                onClick={handleMobileLinkClick}
                className={`text-sm font-medium py-2 border-b border-gray-50 flex justify-between items-center ${isActive ? 'text-brand-maroon' : 'text-gray-600'}`}
              >
                {link.name}
                {isActive && <div className="w-2 h-2 rounded-full bg-brand-green"></div>}
              </Link>
            );
          })}
          {showCtaButton && (
            <NavbarButton
              ctaText={navConfig.ctaText}
              ctaUrl={navConfig.ctaUrl}
              onClick={handleMobileLinkClick}
              className="bg-brand-olive text-white flex items-center justify-center gap-2 px-5 py-3 rounded-full text-sm font-medium mt-2 hover:bg-opacity-90 transition-all"
            />
          )}
        </div>
      )}

      {/* Quick Search Modal */}
      {isSearchOpen && (
        <div
          className="fixed inset-0 z-[200] bg-black/50 backdrop-blur-xs flex items-start justify-center pt-20 px-4"
          onClick={() => setIsSearchOpen(false)}
        >
          <div
            className="bg-white w-full max-w-lg rounded-2xl shadow-2xl border border-gray-100 overflow-hidden"
            onClick={(e) => e.stopPropagation()}
          >
            <div className="flex items-center gap-3 px-4 py-3 border-b border-gray-100">
              <svg className="w-5 h-5 text-brand-maroon shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
              </svg>
              <input
                type="text"
                autoFocus
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                placeholder="Search projects, notices, or news..."
                className="w-full text-sm text-gray-800 placeholder-gray-400 focus:outline-none"
              />
            </div>
            {searchQuery.trim() && (
              <div className="max-h-80 overflow-y-auto divide-y divide-gray-50">
                {searchResults.length === 0 ? (
                  <p className="text-xs text-gray-500 text-center py-8">No matching results found.</p>
                ) : (
                  searchResults.map((item, idx) => (
                    <button
                      key={`${item.path}-${idx}`}
                      type="button"
                      onClick={() => handleSelectSearch(item.path)}
                      className="w-full text-left px-4 py-3 hover:bg-gray-50 flex items-center justify-between gap-3 transition-colors cursor-pointer"
                    >
                      <span className="text-sm font-medium text-gray-800 truncate">{item.name}</span>
                      <span className="text-[10px] font-semibold uppercase tracking-wider px-2 py-0.5 rounded bg-brand-lightGray text-brand-maroon shrink-0">
                        {item.category}
                      </span>
                    </button>
                  ))
                )}
              </div>
            )}
          </div>
        </div>
      )}
    </header>
  );
};

export default Navbar;
