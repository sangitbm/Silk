import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import Logo from './Logo';

const API_BASE = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

const formatSocialUrl = (url) => {
  if (!url || typeof url !== 'string') return '';
  const trimmed = url.trim();
  if (!trimmed) return '';
  return /^https?:\/\//i.test(trimmed) ? trimmed : `https://${trimmed}`;
};

const Footer = () => {
  const [settings, setSettings] = useState(null);

  useEffect(() => {
    fetch(`${API_BASE}/api/site-settings/`)
      .then((res) => (res.ok ? res.json() : null))
      .then((data) => {
        if (data) setSettings(data);
      })
      .catch((err) => console.error("Footer settings fetch error:", err));
  }, []);

  const tagline = settings?.footer_tagline || "Clean Energy\nFor a Brighter Nepal";
  const copyright = settings?.copyright_text || `© ${new Date().getFullYear()} ${settings?.company_name || 'Silk Power Limited'}. All rights reserved.`;

  const linkedin = formatSocialUrl(settings?.linkedin_url);
  const facebook = formatSocialUrl(settings?.facebook_url);
  const youtube = formatSocialUrl(settings?.youtube_url);
  const twitter = formatSocialUrl(settings?.x_twitter_url);

  return (
    <footer className="bg-[#7A1230] text-white py-10 px-4 lg:px-8 relative overflow-hidden transition-colors duration-300">
      <div className="container mx-auto relative z-10">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-12 gap-8 items-start">
          
          {/* 1. Logo & Tagline (Col span 4) */}
          <div className="col-span-1 md:col-span-2 lg:col-span-4 flex flex-col sm:flex-row items-start sm:items-center gap-6 text-left">
            <Logo color="#FFFFFF" className="h-12 w-auto shrink-0" />
            
            {/* Divider */}
            <div className="hidden sm:block w-px h-12 bg-white/30 shrink-0"></div>

            {/* Tagline */}
            <p className="text-[10px] tracking-widest uppercase text-white/80 font-semibold leading-relaxed whitespace-pre-line">
              {tagline}
            </p>
          </div>

          {/* 2. Quick Links (Col span 4 - 2 parallel columns of links with header centered in between) */}
          <div className="col-span-1 md:col-span-2 lg:col-span-4 flex flex-col items-start">
            <div className="w-full max-w-[280px]">
              <h4 className="text-xs font-bold uppercase tracking-wider text-white mb-3 text-center">
                Quick Links
              </h4>
              <div className="grid grid-cols-2 gap-8 text-xs">
                <div className="flex flex-col gap-2">
                  <Link to="/" className="text-white/80 hover:text-white transition-colors">Home</Link>
                  <Link to="/about" className="text-white/80 hover:text-white transition-colors">About Us</Link>
                  <Link to="/business" className="text-white/80 hover:text-white transition-colors">Our Business</Link>
                  <Link to="/projects" className="text-white/80 hover:text-white transition-colors">Projects</Link>
                </div>
                <div className="flex flex-col gap-2">
                  <Link to="/sustainability" className="text-white/80 hover:text-white transition-colors">Sustainability</Link>
                  <Link to="/notices" className="text-white/80 hover:text-white transition-colors">Notices</Link>
                  <Link to="/media" className="text-white/80 hover:text-white transition-colors">Media</Link>
                  <Link to="/investor-relations" className="text-white/80 hover:text-white transition-colors">Investor Relations</Link>
                  <Link to="/contact" className="text-white/80 hover:text-white transition-colors">Contact Us</Link>
                </div>
              </div>
            </div>
          </div>

          {/* 3. Connect With Us (Col span 2) */}
          <div className="col-span-1 md:col-span-1 lg:col-span-2 flex flex-col gap-3">
            <h4 className="text-xs font-bold uppercase tracking-wider text-white">Connect With Us</h4>
            <div className="flex gap-4 items-center pt-0.5">
              {/* LinkedIn */}
              <a 
                href={linkedin || '#'} 
                target={linkedin ? '_blank' : undefined} 
                rel="noopener noreferrer" 
                onClick={(e) => { if (!linkedin) e.preventDefault(); }}
                className="text-white/80 hover:text-white transition-colors cursor-pointer"
                aria-label="LinkedIn"
              >
                <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 24 24">
                  <path d="M19 0h-14c-2.761 0-5 2.239-5 5v14c0 2.761 2.239 5 5 5h14c2.762 0 5-2.239 5-5v-14c0-2.761-2.238-5-5-5zm-11 19h-3v-11h3v11zm-1.5-12.268c-.966 0-1.75-.79-1.75-1.764s.784-1.764 1.75-1.764 1.75.79 1.75 1.764-.783 1.764-1.75 1.764zm13.5 12.268h-3v-5.604c0-3.368-4-3.113-4 0v5.604h-3v-11h3v1.765c1.396-2.586 7-2.777 7 2.476v6.759z" />
                </svg>
              </a>
              
              {/* Facebook */}
              <a 
                href={facebook || '#'} 
                target={facebook ? '_blank' : undefined} 
                rel="noopener noreferrer" 
                onClick={(e) => { if (!facebook) e.preventDefault(); }}
                className="text-white/80 hover:text-white transition-colors cursor-pointer"
                aria-label="Facebook"
              >
                <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 24 24">
                  <path d="M9 8h-3v4h3v12h5v-12h3.642l.358-4h-4v-1.667c0-.955.192-1.333 1.115-1.333h2.885v-5h-3.808c-3.596 0-5.192 1.583-5.192 4.615v3.385z" />
                </svg>
              </a>
              
              {/* YouTube */}
              <a 
                href={youtube || '#'} 
                target={youtube ? '_blank' : undefined} 
                rel="noopener noreferrer" 
                onClick={(e) => { if (!youtube) e.preventDefault(); }}
                className="text-white/80 hover:text-white transition-colors cursor-pointer"
                aria-label="YouTube"
              >
                <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 24 24">
                  <path d="M19.615 3.184c-3.604-.246-11.631-.245-15.23 0-3.897.266-4.356 2.62-4.385 8.816.029 6.185.484 8.549 4.385 8.816 3.6.245 11.626.246 15.23 0 3.897-.266 4.356-2.62 4.385-8.816-.029-6.185-.484-8.549-4.385-8.816zm-10.615 12.816v-8l8 3.993-8 4.007z" />
                </svg>
              </a>

              {/* X / Twitter */}
              {twitter && (
                <a 
                  href={twitter} 
                  target="_blank" 
                  rel="noopener noreferrer" 
                  className="text-white/80 hover:text-white transition-colors"
                  aria-label="X / Twitter"
                >
                  <svg className="w-4 h-4" fill="currentColor" viewBox="0 0 24 24">
                    <path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z" />
                  </svg>
                </a>
              )}
            </div>
          </div>

          {/* 4. Copyright (Col span 2) */}
          <div className="col-span-1 md:col-span-1 lg:col-span-2 flex items-start gap-4 text-xs text-white/80 pt-0.5">
            <div className="hidden lg:block w-px h-12 bg-white/30 shrink-0"></div>
            <p className="text-[11px] leading-relaxed text-white/70 whitespace-pre-line">
              {copyright}
            </p>
          </div>

        </div>
      </div>
    </footer>
  );
};

export default Footer;