# Silk Power Backend - Developer Guide & Architecture

Welcome to the **Silk Power Limited** backend. This codebase powers the corporate website and content management platform for Nepal's premier clean energy developer.

This guide is designed to help any new developer immediately understand the project layout, architecture, conventions, and workflows.

---

## 1. High-Level Architecture

The backend serves two distinct purposes:
1. **Public REST API (`/api/`)**: Built with **Django REST Framework (DRF)**. Read-only and public POST endpoints consumed by the React + Vite frontend (e.g., fetching project details, notices, sustainability goals, submitting contact inquiries).
2. **Management Dashboard (`/dashboard/`)**: Built on top of **Django Unfold** with Tailwind styling and Alpine.js interactivity. Staff members log in at `/admin/` and are automatically directed to `/dashboard/` to manage all site content.

```
                              ┌───────────────────────────────┐
                              │  React + Vite Frontend (SPA)  │
                              └──────────────┬────────────────┘
                                             │ HTTP JSON (GET/POST)
                                             ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                          Django Backend Platform                            │
│                                                                             │
│  ┌───────────────────────────┐         ┌─────────────────────────────────┐  │
│  │    Public REST APIs       │         │  Silk Power Management Panel    │  │
│  │         (/api/)           │         │         (/dashboard/)           │  │
│  └─────────────┬─────────────┘         └────────────────┬────────────────┘  │
│                │                                        │                   │
│                └───────────────────┬────────────────────┘                   │
│                                    ▼                                        │
│               ┌─────────────────────────────────────────┐                   │
│               │   Domain Django Apps & Models (SQLite)  │                   │
│               └─────────────────────────────────────────┘                   │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 2. Django Apps Directory Map

The business logic is organized into clean domain apps:

| App | Purpose & Core Models | Key API Endpoints | Dashboard Manager |
| :--- | :--- | :--- | :--- |
| **`home`** | Global settings, logo, header CTA, hero banners (`SiteSettings`, `HeroSlide`, `PageHeroHeader`) | `GET /api/site-settings/`<br>`GET /api/hero-slides/` | `/dashboard/site-settings/`<br>`/dashboard/hero-slides/` |
| **`about`** | Company milestones, principles, leadership, board (`AboutCompany`, `BoardMember`, `LeadershipMember`, `GovernancePillar`) | `GET /api/about/company/`<br>`GET /api/about/milestones/`<br>`GET /api/about/board/`<br>`GET /api/about/leadership/` | `/dashboard/about-us/` |
| **`business`** | Strategic pillars and business operation sectors (`BusinessOverview`, `BusinessPillar`, `BusinessArea`) | `GET /api/business/overview/`<br>`GET /api/business/pillars/`<br>`GET /api/business/areas/` | `/dashboard/business/` |
| **`projects`** | Hydropower & solar projects, technical specifications, galleries (`Project`, `ProjectSpecification`, `ProjectGalleryImage`) | `GET /api/projects/`<br>`GET /api/projects/<slug>/`<br>`GET /api/projects/hero/` | `/dashboard/projects/` |
| **`sustainability`**| ESG goals, environmental initiatives, impact photo gallery (`SustainabilityInitiative`, `SustainabilityGalleryItem`, `SustainabilityHero`) | `GET /api/sustainability/initiatives/`<br>`GET /api/sustainability/gallery/`<br>`GET /api/sustainability/hero/` | `/dashboard/sustainability/` |
| **`investor`** | Shareholding structure, financial metrics, AGM documents, FAQs (`InvestorStat`, `InvestorDocument`, `InvestorFAQ`) | `GET /api/investor/stats/`<br>`GET /api/investor/documents/`<br>`GET /api/investor/faqs/` | `/dashboard/investor/` |
| **`notices`** | Corporate notices, AGM filings, categories, email alerts (`Notice`, `NoticeCategory`, `NoticeSubscriber`) | `GET /api/notices/`<br>`GET /api/notices/<slug>/`<br>`POST /api/notices/subscribe/` | `/dashboard/notices/` |
| **`contact`** | Physical offices, departments, contact inquiries, FAQ (`ContactSubmission`, `ContactOfficeCard`, `DepartmentDirectory`, `ContactFAQ`) | `POST /api/contact/`<br>`GET /api/contact/offices/`<br>`GET /api/contact/directory/` | `/dashboard/contact/` |
| **`media_app`** | Press releases, photo gallery, videos, downloadable media kit assets (`MediaArticle`, `GalleryImage`, `MediaVideo`, `MediaKitAsset`) | `GET /api/media/articles/`<br>`GET /api/media/gallery/`<br>`GET /api/media/videos/`<br>`GET /api/media/mediakit/` | Managed via Unfold Changelists |
| **`core`** | Admin search engine, dashboard view package, and custom template tags | N/A | Central Dashboard Hub |

---

## 3. Management Dashboard Structure (`core/dashboard/`)

Instead of burying all view logic in a giant monolithic file, all dashboard controllers are modularized inside `backend/core/dashboard/`:

```
backend/core/dashboard/
├── __init__.py           # Package exports exposing all views for urls.py
├── overview.py           # dashboard_view: Key metrics, project counts & recent inquiry submissions
├── site_settings.py      # site_settings_view: Corporate name, logo upload, footer & legal copyright
├── about.py              # about_view: Company profile, board members, executive team & governance
├── business.py           # business_view: Strategic business pillars and operational areas
├── projects.py           # projects_view: Project portfolios, specs table, and project gallery
├── sustainability.py     # sustainability_view: ESG goals, CSR initiatives, and photo gallery
├── investor.py           # investor_view: Shareholding, key financial stats, AGM filings & documents
├── hero_slides.py        # hero_slides_view: Page-by-page header crossfade slides & title texts
├── contact.py            # contact_view: Single contact hub (phones, emails, offices, social media & inbox)
└── notices.py            # notices_view: Notices CRUD, dynamic categories & email subscribers
```

### Pattern for Dashboard Controllers:
Every dashboard view follows a predictable 3-part pattern:
1. **GET Loading**: Loads model singletons and querysets for the active tab (`tab = request.GET.get('tab', 'default')`).
2. **POST Action Handling**: Inspects `action = request.POST.get('action')` and saves form changes.
3. **Template Context**: Bundles admin navigation context via `admin.site.each_context(request)` and renders the corresponding template in `templates/admin/`.

---

## 4. Settings Search Engine (`core/search.py`)

The Unfold command palette and sidebar search box are powered by `backend/core/search.py`.
- **Why it exists**: Default Django admin search only searches database tables (`auth.User`, `admin.LogEntry`, etc.).
- **What it does**: Intercepts `admin.site._search_apps` and `admin.site._search_models` to return matching **settings sections and dashboard tabs** based on smart keyword relevance scoring.
- When an administrator types *"facebook"*, *"phone"*, *"board"*, or *"notices"*, it immediately links them to the exact tab where that item is configured.

---

## 5. Development Quickstart

### Activate Virtual Environment
```bash
# Windows PowerShell:
.\venv\Scripts\Activate.ps1

# Linux / macOS:
source venv/bin/activate
```

### Run System Health Check
```bash
python manage.py check
```

### Run Migrations
```bash
python manage.py migrate
```

### Start Development Server
```bash
python manage.py runserver
```

---

## 6. How to Add a New Feature

### Adding a New Field to a Page:
1. Add the field to the relevant model (e.g. `backend/home/models.py` or `backend/about/models.py`).
2. Run `python manage.py makemigrations` and `python manage.py migrate`.
3. Add the field to the app's serializer in `serializers.py` so the frontend receives it.
4. Add the input field to the dashboard template in `backend/templates/admin/`.
5. Update the corresponding view in `backend/core/dashboard/<section>.py` to save the new field in POST handling.
6. Run `python manage.py check` to verify.
