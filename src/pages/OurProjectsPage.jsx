import React, { useEffect, useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import ProjectsHero from '../components/projects/ProjectsHero';
import ProjectsSidebar from '../components/projects/ProjectsSidebar';
import ProjectDetails from '../components/projects/ProjectDetails';

const OurProjectsPage = () => {
  const { slug } = useParams();
  const navigate = useNavigate();
  const [projects, setProjects] = useState([]);

  useEffect(() => {
    const fetchProjects = async () => {
      try {
        const response = await fetch('http://127.0.0.1:8000/api/projects/');
        if (response.ok) {
          const data = await response.json();
          setProjects(data);
        }
      } catch (err) {
        console.error('Failed to load projects list:', err);
      }
    };

    fetchProjects();
  }, []);

  const selectedSlug = slug || (projects[0] && projects[0].slug) || 'luja-khola-hydropower-project';

  const handleSelectProject = (newSlug) => {
    navigate(`/projects/${newSlug}`);
  };

  return (
    <div className="bg-white">
      <ProjectsHero />
      <div className="container mx-auto px-4 lg:px-8 py-16 flex flex-col lg:flex-row gap-12 relative">
        <ProjectsSidebar
          projects={projects}
          selectedSlug={selectedSlug}
          onSelectProject={handleSelectProject}
        />
        <div className="flex-1 min-w-0">
          <ProjectDetails slug={selectedSlug} />
        </div>
      </div>
    </div>
  );
};

export default OurProjectsPage;
