import React, { useState } from 'react';

const ProjectsSidebar = ({ projects = [], selectedSlug, onSelectProject }) => {
  const [mobileOpen, setMobileOpen] = useState(false);
  const selectedProject = projects.find(p => p.slug === selectedSlug);

  return (
    <div className="w-full lg:w-64 flex-shrink-0 flex flex-col justify-between gap-6">
      {/* Mobile toggle */}
      <button
        className="lg:hidden w-full flex justify-between items-center px-4 py-3 bg-brand-lightGray border border-gray-200 rounded-lg text-sm font-semibold text-brand-maroon"
        onClick={() => setMobileOpen(o => !o)}
      >
        <span>{selectedProject?.name || 'Select Project'}</span>
        <svg className={`w-4 h-4 transition-transform ${mobileOpen ? 'rotate-180' : ''}`} fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M19 9l-7 7-7-7" />
        </svg>
      </button>
      <div className={`${mobileOpen ? 'block' : 'hidden'} lg:block`}>
        <h3 className="text-xs font-bold text-gray-400 uppercase tracking-wider px-4 mb-2">
          Projects Portfolio
        </h3>
        
        <ul className="flex flex-col space-y-1">
          {projects.map((project) => {
            const isSelected = selectedSlug === project.slug;
            return (
              <li key={project.id || project.slug}>
                <button
                  type="button"
                  onClick={() => { onSelectProject && onSelectProject(project.slug); setMobileOpen(false); }}
                  className={`w-full text-left px-4 py-3 text-sm transition-colors border-l-2 flex flex-col ${
                    isSelected
                      ? 'border-brand-maroon bg-brand-lightGray text-brand-maroon font-semibold shadow-sm'
                      : 'border-transparent text-gray-600 hover:text-brand-maroon hover:bg-gray-50'
                  }`}
                >
                  <span>{project.name}</span>
                  {project.capacity && (
                    <span className="text-[11px] font-normal text-gray-500 mt-0.5">
                      {project.capacity} • {project.status}
                    </span>
                  )}
                </button>
              </li>
            );
          })}
        </ul>
      </div>

      {/* Quick Page Sections */}
      <div className="border-t border-gray-100 pt-4">
        <h4 className="text-[11px] font-bold text-gray-400 uppercase tracking-wider px-4 mb-2">
          On This Page
        </h4>
        <ul className="flex flex-col space-y-1 text-xs text-gray-600">
          <li>
            <a href="#specifications" className="block px-4 py-1.5 hover:text-brand-maroon transition-colors">
              Technical Specifications
            </a>
          </li>
          <li>
            <a href="#schematic-overview" className="block px-4 py-1.5 hover:text-brand-maroon transition-colors">
              Process Flow Diagram
            </a>
          </li>
          <li>
            <a href="#project-gallery" className="block px-4 py-1.5 hover:text-brand-maroon transition-colors">
              Project Gallery
            </a>
          </li>
        </ul>
      </div>
    </div>
  );
};

export default ProjectsSidebar;
