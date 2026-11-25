from types import MethodType
from typing import Any, List
from django.contrib import admin
from unfold.dataclasses import SearchResult


SETTINGS_INDEX = [
   
    {
        "title": "Site Settings",
        "section": "General",
        "description": "Website identity, branding, contacts, social media & footer",
        "link": "/dashboard/site-settings/",
        "icon": "settings",
        "is_main": True,
        "keywords": ["site", "settings", "general", "branding", "identity", "config", "configuration", "logo", "footer", "meta"],
    },
    {
        "title": "Branding & Site Logo",
        "section": "Site Settings",
        "description": "Header logo, site favicon, dark mode logos and brand identity",
        "link": "/dashboard/site-settings/",
        "icon": "badge",
        "keywords": ["logo", "branding", "favicon", "icon", "brand", "site logo", "identity"],
    },
    {
        "title": "General Contact & Social Links",
        "section": "Contact Us",
        "description": "Public support email, contact phone, office address & social media URLs",
        "link": "/dashboard/contact/?tab=global",
        "icon": "share",
        "keywords": ["contact", "email", "phone", "hotline", "social", "facebook", "twitter", "linkedin", "instagram", "youtube", "address", "telephone"],
    },
    {
        "title": "Navbar CTA Button",
        "section": "Site Settings",
        "description": "Header action button text and target navigation link",
        "link": "/dashboard/site-settings/",
        "icon": "smart_button",
        "keywords": ["navbar cta", "header button", "cta", "call to action", "button link", "header cta"],
    },
    {
        "title": "Footer & Copyright Notice",
        "section": "Site Settings",
        "description": "Footer copyright text, registered numbers and legal disclosures",
        "link": "/dashboard/site-settings/",
        "icon": "copyright",
        "keywords": ["footer", "copyright", "legal", "registration", "notice", "disclaimer"],
    },

  
    {
        "title": "Hero Banners & Slide Manager",
        "section": "Hero Banners",
        "description": "Multi-photo crossfade background sliders across all page headers",
        "link": "/dashboard/hero-slides/",
        "icon": "view_carousel",
        "is_main": True,
        "keywords": ["hero", "banner", "slide", "slider", "slideshow", "header image", "background", "crossfade", "carousel"],
    },
    {
        "title": "Home Page Hero Banner",
        "section": "Hero Banners",
        "description": "Background image slider and headings for the Home page",
        "link": "/dashboard/hero-slides/?page=home",
        "icon": "home",
        "keywords": ["home hero", "home banner", "homepage slider", "home"],
    },
    {
        "title": "About Us Hero Banner",
        "section": "Hero Banners",
        "description": "Background image slider and headings for the About Us page",
        "link": "/dashboard/hero-slides/?page=about",
        "icon": "info",
        "keywords": ["about hero", "about banner", "about slider"],
    },
    {
        "title": "Our Business Hero Banner",
        "section": "Hero Banners",
        "description": "Background image slider and headings for Our Business page",
        "link": "/dashboard/hero-slides/?page=business",
        "icon": "business",
        "keywords": ["business hero", "business banner", "business slider"],
    },
    {
        "title": "Our Projects Hero Banner",
        "section": "Hero Banners",
        "description": "Background image slider and headings for Our Projects page",
        "link": "/dashboard/hero-slides/?page=projects",
        "icon": "engineering",
        "keywords": ["projects hero", "projects banner", "projects slider"],
    },
    {
        "title": "Sustainability Hero Banner",
        "section": "Hero Banners",
        "description": "Background image slider and headings for Sustainability page",
        "link": "/dashboard/hero-slides/?page=sustainability",
        "icon": "eco",
        "keywords": ["sustainability hero", "sustainability banner", "sustainability slider"],
    },
    {
        "title": "Investor Relations Hero Banner",
        "section": "Hero Banners",
        "description": "Background image slider and headings for Investor Relations page",
        "link": "/dashboard/hero-slides/?page=investor",
        "icon": "trending_up",
        "keywords": ["investor hero", "investor banner", "investor slider"],
    },
    {
        "title": "Notices Hero Banner",
        "section": "Hero Banners",
        "description": "Background image slider and headings for Notices & Announcements page",
        "link": "/dashboard/hero-slides/?page=notices",
        "icon": "campaign",
        "keywords": ["notices hero", "notices banner", "notices slider"],
    },
    {
        "title": "Media & Press Hero Banner",
        "section": "Hero Banners",
        "description": "Background image slider and headings for Media & Press page",
        "link": "/dashboard/hero-slides/?page=media",
        "icon": "photo_library",
        "keywords": ["media hero", "media banner", "press slider"],
    },
    {
        "title": "Contact Us Hero Banner",
        "section": "Hero Banners",
        "description": "Background image slider and headings for Contact Us page",
        "link": "/dashboard/hero-slides/?page=contact",
        "icon": "alternate_email",
        "keywords": ["contact hero", "contact banner", "contact slider"],
    },

    # =========================================================================
    # 3. ABOUT US SETTINGS
    # =========================================================================
    {
        "title": "About Us Settings",
        "section": "About Us",
        "description": "Manage all content for About Us (overview, leadership, board & history)",
        "link": "/dashboard/about-us/",
        "icon": "info",
        "is_main": True,
        "keywords": ["about us", "about", "company", "corporate", "who we are"],
    },
    {
        "title": "About Hero Section",
        "section": "About Us",
        "description": "Header title, eyebrow tag & banner subtitle for About Us",
        "link": "/dashboard/about-us/?tab=about-hero",
        "icon": "image",
        "keywords": ["about hero", "banner header", "tagline", "eyebrow"],
    },
    {
        "title": "Who We Are",
        "section": "About Us",
        "description": "Company narrative, key bullet points & showcase image",
        "link": "/dashboard/about-us/?tab=who-we-are",
        "icon": "info",
        "keywords": ["who we are", "overview", "introduction", "company profile", "narrative"],
    },
    {
        "title": "Founding Principles",
        "section": "About Us",
        "description": "Core guiding values, mission ethics & operational principles",
        "link": "/dashboard/about-us/?tab=founding-principles",
        "icon": "lightbulb",
        "keywords": ["founding principles", "principles", "core values", "ethics", "values", "guiding principles"],
    },
    {
        "title": "Vision & Mission",
        "section": "About Us",
        "description": "Long-term vision statement and core strategic mission",
        "link": "/dashboard/about-us/?tab=vision-mission",
        "icon": "visibility",
        "keywords": ["vision", "mission", "strategic vision", "purpose", "goals"],
    },
    {
        "title": "Our History & Milestones",
        "section": "About Us",
        "description": "Corporate timeline, historical milestones & achievements",
        "link": "/dashboard/about-us/?tab=our-history",
        "icon": "timeline",
        "keywords": ["history", "milestones", "timeline", "story", "founded", "achievements"],
    },
    {
        "title": "Board of Directors",
        "section": "About Us",
        "description": "Chairman, executive board members & director profiles",
        "link": "/dashboard/about-us/?tab=board-of-directors",
        "icon": "groups",
        "keywords": ["board of directors", "board", "directors", "chairman", "board members"],
    },
    {
        "title": "Leadership Team",
        "section": "About Us",
        "description": "Managing Director, CEO, CFO & executive management team",
        "link": "/dashboard/about-us/?tab=leadership",
        "icon": "badge",
        "keywords": ["leadership", "management", "executives", "ceo", "cfo", "officers", "director"],
    },
    {
        "title": "Ownership Structure",
        "section": "About Us",
        "description": "Promoter shares, public equity percentage & shareholder breakdown",
        "link": "/dashboard/about-us/?tab=ownership",
        "icon": "pie_chart",
        "keywords": ["ownership", "shareholding", "promoter", "public", "equity", "breakdown", "shares"],
    },
    {
        "title": "Corporate Governance",
        "section": "About Us",
        "description": "Audit committee, regulatory compliance & corporate ethics",
        "link": "/dashboard/about-us/?tab=governance",
        "icon": "shield",
        "keywords": ["governance", "compliance", "audit", "committee", "ethics", "statutory", "regulations"],
    },
    {
        "title": "Our Presence & Facilities",
        "section": "About Us",
        "description": "Operational sites, plant locations & registered regional offices",
        "link": "/dashboard/about-us/?tab=our-presence",
        "icon": "place",
        "keywords": ["presence", "locations", "plants", "sites", "facilities", "geographic"],
    },

    # =========================================================================
    # 4. BUSINESS SECTIONS SETTINGS
    # =========================================================================
    {
        "title": "Business Sections Management",
        "section": "Business",
        "description": "Strategic business model, clean energy pillars & commercial areas",
        "link": "/dashboard/business/",
        "icon": "business",
        "is_main": True,
        "keywords": ["business", "commercial", "operations", "energy", "power generation"],
    },
    {
        "title": "Business Overview & Core",
        "section": "Business",
        "description": "Core competencies, business architecture & overview",
        "link": "/dashboard/business/?tab=overview",
        "icon": "dashboard",
        "keywords": ["business overview", "core", "strengths", "competencies", "model"],
    },
    {
        "title": "Strategic Pillars",
        "section": "Business",
        "description": "Key growth pillars, operational excellence & innovation",
        "link": "/dashboard/business/?tab=pillars",
        "icon": "flag",
        "keywords": ["strategic pillars", "pillars", "growth", "strategy", "innovation"],
    },
    {
        "title": "Business Areas",
        "section": "Business",
        "description": "Hydroelectric generation, clean power transmission & grid services",
        "link": "/dashboard/business/?tab=areas",
        "icon": "domain",
        "keywords": ["business areas", "hydropower", "transmission", "clean power", "grid"],
    },

    # =========================================================================
    # 5. PROJECTS SETTINGS
    # =========================================================================
    {
        "title": "Projects Management",
        "section": "Projects",
        "description": "Hydroelectric project details, capacity specs, progress & gallery",
        "link": "/dashboard/projects/",
        "icon": "engineering",
        "is_main": True,
        "keywords": ["projects", "hydro", "plant", "power project", "capacity", "construction"],
    },
    {
        "title": "Project Hero Banner",
        "section": "Projects",
        "description": "Projects page banner title, subtitle & background photo",
        "link": "/dashboard/projects/?tab=hero",
        "icon": "web_stories",
        "keywords": ["project hero", "project banner", "project header"],
    },
    {
        "title": "Project Core Details",
        "section": "Projects",
        "description": "Power capacity (MW), river basin, turbine specs, location & timeline",
        "link": "/dashboard/projects/?tab=details",
        "icon": "info",
        "keywords": ["core details", "project details", "megawatt", "capacity", "turbine", "river basin", "location"],
    },
    {
        "title": "Project Visual Gallery",
        "section": "Projects",
        "description": "High-resolution construction and site photography gallery",
        "link": "/dashboard/projects/?tab=gallery",
        "icon": "photo_library",
        "keywords": ["project gallery", "site photos", "construction gallery", "photos"],
    },

    # =========================================================================
    # 6. SUSTAINABILITY SETTINGS
    # =========================================================================
    {
        "title": "Sustainability Control Center",
        "section": "Sustainability",
        "description": "Environmental initiatives, community CSR programs & photo gallery",
        "link": "/dashboard/sustainability/",
        "icon": "eco",
        "is_main": True,
        "keywords": ["sustainability", "environment", "csr", "esg", "green", "carbon", "community"],
    },
    {
        "title": "Sustainability Initiatives & Commitments",
        "section": "Sustainability",
        "description": "Biodiversity protection, reforestation & local community CSR projects",
        "link": "/dashboard/sustainability/?tab=initiatives",
        "icon": "eco",
        "keywords": ["initiatives", "commitments", "csr", "esg", "reforestation", "biodiversity", "community"],
    },
    {
        "title": "Sustainability Impact Photo Gallery",
        "section": "Sustainability",
        "description": "Community empowerment & environmental impact photo showcase",
        "link": "/dashboard/sustainability/?tab=gallery",
        "icon": "photo_library",
        "keywords": ["sustainability gallery", "impact photos", "community photos"],
    },
    {
        "title": "Sustainability Hero & Quote",
        "section": "Sustainability",
        "description": "Sustainability philosophy, header statement & executive quote",
        "link": "/dashboard/sustainability/?tab=hero",
        "icon": "format_quote",
        "keywords": ["sustainability hero", "quote", "philosophy", "environmental quote"],
    },

    # =========================================================================
    # 7. INVESTOR RELATIONS SETTINGS
    # =========================================================================
    {
        "title": "Investor Relations Settings",
        "section": "Investor Relations",
        "description": "Shareholding pattern, financial metrics, AGM documents & investor FAQs",
        "link": "/dashboard/investor/",
        "icon": "trending_up",
        "is_main": True,
        "keywords": ["investor", "shareholders", "finance", "financial", "disclosures", "stocks"],
    },
    {
        "title": "Shareholding & Trust",
        "section": "Investor Relations",
        "description": "Promoter group vs public equity ownership structure",
        "link": "/dashboard/investor/?tab=shareholding",
        "icon": "pie_chart",
        "keywords": ["shareholding", "promoter share", "public share", "equity", "trust", "shares"],
    },
    {
        "title": "Financial Highlights & Fast Facts",
        "section": "Investor Relations",
        "description": "Key financial performance indicators, growth metrics & revenue figures",
        "link": "/dashboard/investor/?tab=stats",
        "icon": "analytics",
        "keywords": ["financial highlights", "fast facts", "stats", "revenue", "ebitda", "profit", "growth", "numbers"],
    },
    {
        "title": "Investor Reports & Documents",
        "section": "Investor Relations",
        "description": "Annual reports, quarterly financial filings & audit disclosures",
        "link": "/dashboard/investor/?tab=documents",
        "icon": "description",
        "keywords": ["reports", "documents", "financial reports", "annual report", "audit", "quarterly", "filings", "pdf"],
    },
    {
        "title": "Investor FAQs",
        "section": "Investor Relations",
        "description": "Investor inquiries, dividend queries & shareholder FAQs",
        "link": "/dashboard/investor/?tab=faqs",
        "icon": "help",
        "keywords": ["investor faqs", "shareholder questions", "dividends", "ipo", "agm faq"],
    },

    # =========================================================================
    # 8. CONTACT US SETTINGS
    # =========================================================================
    {
        "title": "Contact Us Settings",
        "section": "Contact Us",
        "description": "Office addresses, hotline numbers, inquiry forms & directory",
        "link": "/dashboard/contact/",
        "icon": "support_agent",
        "is_main": True,
        "keywords": ["contact", "support", "inquiry", "email", "phone", "hotline", "office"],
    },
    {
        "title": "Shared Contact & Social Channels",
        "section": "Contact Us",
        "description": "Global official contact phone numbers, support email, HQ address & social media channels",
        "link": "/dashboard/contact/?tab=global",
        "icon": "public",
        "keywords": ["shared offices", "phone numbers", "support email", "hotline", "global contact", "contact", "hq", "social", "facebook", "linkedin", "youtube", "twitter"],
    },
    {
        "title": "Header Contact Button & Quick Search",
        "section": "Contact Us",
        "description": "Navbar inquiry CTA button, search toggle & header links",
        "link": "/dashboard/contact/?tab=navbar",
        "icon": "web_asset",
        "keywords": ["header button", "navbar search", "quick search", "contact button", "cta"],
    },
    {
        "title": "Contact Page Hero Banner",
        "section": "Contact Us",
        "description": "Contact Us page header banner, title & prompt message",
        "link": "/dashboard/contact/?tab=hero",
        "icon": "view_carousel",
        "keywords": ["contact hero", "contact banner", "contact header"],
    },
    {
        "title": "Office Cards & Addresses",
        "section": "Contact Us",
        "description": "Registered headquarters, site project office & regional office cards",
        "link": "/dashboard/contact/?tab=offices",
        "icon": "apartment",
        "keywords": ["office cards", "hq address", "site office", "branch address", "contact card"],
    },
    {
        "title": "Department Directory",
        "section": "Contact Us",
        "description": "Direct extensions, email routing & department phone lines",
        "link": "/dashboard/contact/?tab=directory",
        "icon": "groups",
        "keywords": ["department directory", "directory", "extensions", "procurement email", "hr phone", "finance contact"],
    },
    {
        "title": "Map Coordinates & Pin Locations",
        "section": "Contact Us",
        "description": "Google Maps embed URL, GPS coordinates & office pins",
        "link": "/dashboard/contact/?tab=locations",
        "icon": "pin_drop",
        "keywords": ["map", "google maps", "coordinates", "gps", "pins", "location map"],
    },
    {
        "title": "Contact FAQs",
        "section": "Contact Us",
        "description": "General visitor questions, customer inquiries & office FAQs",
        "link": "/dashboard/contact/?tab=faqs",
        "icon": "quiz",
        "keywords": ["contact faqs", "general inquiries", "questions", "customer service"],
    },
    {
        "title": "Contact Messages Inbox",
        "section": "Contact Us",
        "description": "Incoming inquiries, submissions & website messages inbox",
        "link": "/dashboard/contact/?tab=messages",
        "icon": "contact_mail",
        "keywords": ["inbox", "messages", "submissions", "received inquiries", "contact form messages"],
    },

    # =========================================================================
    # 9. NOTICES SETTINGS
    # =========================================================================
    {
        "title": "Notice Management",
        "section": "Notices",
        "description": "Official company announcements, circulars, tenders & drafts",
        "link": "/dashboard/notices/",
        "icon": "campaign",
        "is_main": True,
        "keywords": ["notices", "announcements", "circulars", "corporate", "agm notice", "financial notice", "tender"],
    },
    {
        "title": "Manage Notice Categories",
        "section": "Notices",
        "description": "Add, edit and remove notice categories (Corporate, Financial, Procurement, etc.)",
        "link": "/dashboard/notices/",
        "icon": "category",
        "keywords": ["notice categories", "categories", "add category", "remove category", "edit category"],
    },
    {
        "title": "Notice Page Settings & Subscribers",
        "section": "Notices",
        "description": "Alert Service, verification desk, letterhead note & newsletter subscribers",
        "link": "/dashboard/notices/",
        "icon": "tune",
        "keywords": ["notice settings", "verification desk", "alert service", "subscribers", "letterhead", "privacy note"],
    },

    # =========================================================================
    # 10. MANAGEMENT DASHBOARD OVERVIEW
    # =========================================================================
    {
        "title": "Management Dashboard",
        "section": "Overview",
        "description": "Silk Power website overview, quick metrics, notices & active projects",
        "link": "/dashboard/",
        "icon": "dashboard",
        "is_main": True,
        "keywords": ["dashboard", "management dashboard", "overview", "metrics", "home"],
    },
]


def search_settings(search_term: str) -> List[SearchResult]:
    """
    Searches the settings index with smart relevance ranking:
    1. Exact title match
    2. Main section boost
    3. Title starts with query
    4. Query appears in title
    5. Query appears in section name
    6. Query appears in keywords or description
    """
    term = (search_term or "").strip().lower()
    if not term:
        # Return primary settings sections by default
        return [
            SearchResult(
                title=item["title"],
                description=f"{item['section']} Settings • {item['description']}",
                link=item["link"],
                icon=item["icon"],
            )
            for item in SETTINGS_INDEX if item.get("is_main")
        ]

    words = [w for w in term.split() if w]
    scored = []

    for item in SETTINGS_INDEX:
        title_lower = item["title"].lower()
        section_lower = item["section"].lower()
        desc_lower = item["description"].lower()
        kw_str = " ".join(item.get("keywords", [])).lower()
        haystack = f"{title_lower} {section_lower} {desc_lower} {kw_str}"

        if all(w in haystack for w in words):
            score = 0
            if item.get("is_main"):
                score += 25
            if title_lower == term:
                score += 100
            elif title_lower.startswith(term):
                score += 80
            elif term in title_lower:
                score += 50
            elif term in section_lower:
                score += 35
            elif any(w in title_lower for w in words):
                score += 25
            elif any(w in kw_str for w in words):
                score += 15
            else:
                score += 5
            scored.append((score, item))

    scored.sort(key=lambda x: x[0], reverse=True)

    results: List[SearchResult] = []
    for _, item in scored:
        results.append(
            SearchResult(
                title=item["title"],
                description=f"{item['section']} Settings",
                link=item["link"],
                icon=item["icon"],
            )
        )
    return results


def _custom_search_apps(self, app_list: List[dict], search_term: str) -> List[SearchResult]:
    return search_settings(search_term)


def _custom_search_models(self, request, app_list, search_term, allowed_models=None) -> List[SearchResult]:
    return []


def init_admin_settings_search():
    admin.site._search_apps = MethodType(_custom_search_apps, admin.site)
    admin.site._search_models = MethodType(_custom_search_models, admin.site)
