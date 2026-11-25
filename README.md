# Silk Power Web Platform

Corporate website and content management platform for **Silk Power Limited**, built with a **React + Vite** frontend and a **Django + Django REST Framework + Unfold** backend.

---

## Tech Stack

- **Frontend:** React 19, Vite 8, React Router DOM 7, Tailwind CSS 4 (`package.json`)
- **Backend:** Django 6.1, Django REST Framework 3.18, Django Unfold 0.110, django-cors-headers 4.9, Pillow 13 (`backend/requirements.txt`)
- **Database:** SQLite (`backend/db.sqlite3`)

---

## Setup

### Backend (`backend/`)

```bash
cd backend
python -m venv venv
# Windows PowerShell:
.\venv\Scripts\Activate.ps1
# Linux/macOS:
# source venv/bin/activate

pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

### Frontend (repo root)

```bash
npm install
npm run dev
```

---

## New Django Models Added (vs. `Shishir-Pathak/silk-power` `c8e1e84`)

Compared to the base repository (`c8e1e84`), **14 new models** have been added across **7 Django apps** (plus schema extensions on 2 existing models and `Notice.category` choices).

### 1. Added in Commit `1872b50` (5 Models)

| App | Model | DB Table | Migration | Key Fields | API Endpoint |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `about` | `LeadershipMember` | `about_leadershipmember` (default) | `backend/about/migrations/0002_governancepillar_leadershipmember_and_more.py` | `title`, `description`, `order`, `is_active` | `GET /api/about/leadership/` |
| `about` | `GovernancePillar` | `about_governancepillar` (default) | `backend/about/migrations/0002_governancepillar_leadershipmember_and_more.py` | `title`, `description`, `order`, `is_active` | `GET /api/about/governance/` |
| `projects` | `ProjectHero` | `core_projecthero` | `backend/projects/migrations/0002_projecthero_projectflowstep.py` | `title`, `subtitle`, `background_image`, `background_image_url`, `tagline` | `GET /api/projects/hero/` |
| `projects` | `ProjectFlowStep` | `core_projectflowstep` | `backend/projects/migrations/0002_projecthero_projectflowstep.py` | `project` (FK -> `projects.Project`), `step_number`, `title`, `line_one`, `line_two`, `order` | Nested `flow_steps` in `GET /api/projects/` and `GET /api/projects/<slug>/` |
| `sustainability` | `SustainabilityHero` | `core_sustainabilityhero` | `backend/sustainability/migrations/0002_sustainabilityhero.py` | `title`, `subtitle`, `tagline`, `side_tagline`, `quote_text`, `background_image`, `background_image_url` | `GET /api/sustainability/hero/` |

### 2. Added Since Commit `1872b50` (9 Models)

| App | Model | DB Table | Migration(s) | Key Fields | API Endpoint |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `home` | `HeroSlide` | `home_heroslide` (default) | `backend/home/migrations/0004_heroslide.py` | `page`, `title`, `subtitle`, `image`, `image_url`, `order`, `is_active`, `created_at` | `GET /api/hero-slides/` (optional `?page=<page>`) |
| `home` | `PageHeroHeader` | `home_pageheroheader` (default) | `backend/home/migrations/0005_pageheroheader.py` | `page`, `title`, `subtitle`, `tagline_left`, `tagline_right`, `side_tagline`, `extra_note`, `updated_at` | `GET /api/hero-header/?page=<page>` |
| `media_app` | `MediaKitAsset` | `news_mediakitasset` | `backend/media_app/migrations/0002_mediakitasset.py` | `title`, `file_format`, `file_size`, `description`, `file`, `file_url`, `order`, `is_active` | `GET /api/media/kit/` |
| `notices` | `NoticePageSettings` | `notices_noticepagesettings` (default) | `backend/notices/migrations/0003_noticepagesettings_alter_notice_category.py` | `alert_eyebrow`, `alert_title`, `alert_description`, `alert_privacy_note`, `desk_title`, `desk_subtitle`, `desk_description`, `desk_email`, `desk_hotline`, `desk_location`, `letterhead_company`, `letterhead_address`, `letterhead_registration`, `letterhead_email`, `letterhead_phone`, `stamp_title`, `stamp_location`, `updated_at` | `GET /api/notices/settings/` |
| `contact` | `ContactFAQ` | `contact_contactfaq` (default) | `backend/contact/migrations/0002_contactfaq_officelocation.py` | `question`, `answer`, `order`, `is_active` | `GET /api/contact/faqs/` |
| `contact` | `OfficeLocation` | `contact_officelocation` (default) | `backend/contact/migrations/0002_contactfaq_officelocation.py` | `location_id`, `name`, `district`, `coords`, `elevation`, `access`, `visiting_notes`, `order`, `is_active` | `GET /api/contact/locations/` |
| `contact` | `ContactOfficeCard` | `contact_contactofficecard` (default) | `backend/contact/migrations/0003_contactofficecard_contactpagesettings_and_more.py`, `0004_seed_contact_cards_and_directory.py` | `office_type`, `badge`, `icon`, `address`, `phone`, `email`, `hours`, `order`, `is_active` | `GET /api/contact/offices/` |
| `contact` | `ContactPageSettings` | `contact_contactpagesettings` (default) | `backend/contact/migrations/0003_contactofficecard_contactpagesettings_and_more.py` | `directory_title`, `directory_subtitle`, `response_badge`, `updated_at` | `GET /api/contact/directory/` |
| `contact` | `DepartmentDirectory` | `contact_departmentdirectory` (default) | `backend/contact/migrations/0003_contactofficecard_contactpagesettings_and_more.py`, `0004_seed_contact_cards_and_directory.py` | `name`, `purpose`, `email`, `order`, `is_active` | `GET /api/contact/directory/` (`departments` list) |

---

## Existing Models Extended with New Fields

- **`about.AboutCompany`** (`core_aboutcompany`, migrations `0002`, `0003`, `0004`):
  - Vision & Mission: `vision_title`, `vision_text`, `mission_title`, `mission_text`
  - Ownership: `ownership_promoter_percent`, `ownership_public_percent`, `ownership_description`
  - About Hero: `hero_background_image`, `hero_tagline_left`, `hero_tagline_right`, `hero_subtitle`, `hero_project_name`, `hero_project_label`, `hero_project_location`
- **`home.SiteSettings`** (`core_sitesettings`, migrations `0002`, `0003`, `0006`):
  - Contact: `contact_number`, `contact_email`
  - Footer & Social: `footer_tagline`, `copyright_text`, `linkedin_url`, `facebook_url`, `youtube_url`, `x_twitter_url`
  - Navbar: `show_navbar_cta`, `navbar_cta_text`, `navbar_cta_url`, `show_navbar_search`
- **`notices.Notice`** (`news_notice`, migration `0003`):
  - Added `CATEGORY_CHOICES` (`Corporate & AGM`, `Financial Results`, `Procurement & Tenders`, `Public & Shareholder`) and unique slug auto-generation.
