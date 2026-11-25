from django.shortcuts import render, redirect
from django.contrib import admin, messages

from home.models import SiteSettings, HeroSlide, PageHeroHeader
from about.models import (
    AboutCompany,
    FoundingPrinciple,
    CompanyMilestone,
    BoardMember,
    LeadershipMember,
    GovernancePillar,
)


def about_view(request):
    company = AboutCompany.objects.first()
    if not company:
        company = AboutCompany.objects.create()

    site_settings = SiteSettings.objects.first()
    if not site_settings:
        site_settings = SiteSettings.objects.create()

    about_hero = PageHeroHeader.objects.filter(page="about").first()
    if not about_hero:
        about_hero = PageHeroHeader.objects.create(
            page="about",
            title="About Us",
            subtitle=company.hero_subtitle,
            tagline_left=company.hero_tagline_left or "Clean Energy",
            tagline_right=company.hero_tagline_right or "For a Brighter Nepal",
            side_tagline="Rivers\nPeople\nProgress",
        )
    active_tab = request.GET.get("tab", "about-hero")

    if request.method == "POST":
        action = request.POST.get("action")
        active_tab = request.POST.get("tab", "about-hero")

        if action == "save_hero":
            _save_about_hero(request, company, about_hero)
        elif action == "save_company":
            _save_company_story(request, company)
        elif action == "save_principles_all":
            _save_founding_principles(request)
        elif action == "save_vision_mission":
            _save_vision_mission(request, company)
        elif action == "save_milestones_all":
            _save_milestones(request)
        elif action == "save_directors_all":
            _save_board_directors(request)
        elif action == "save_leadership_all":
            _save_leadership_members(request)
        elif action == "save_ownership":
            _save_ownership_structure(request, company)
        elif action == "save_governance_all":
            _save_governance_pillars(request)
        elif action == "save_presence":
            _save_office_presence(request, site_settings)

        return redirect(f"/dashboard/about-us/?tab={active_tab}")

    context = _build_about_context(request, company, site_settings, about_hero, active_tab)
    return render(request, "admin/about_view.html", context)


def _save_about_hero(request, company, about_hero):
    hero_title = request.POST.get("hero_title", "").strip() or "About Us"
    hero_side_tagline = request.POST.get("hero_side_tagline", "").strip()

    company.hero_tagline_left = request.POST.get("hero_tagline_left", company.hero_tagline_left).strip()
    company.hero_tagline_right = request.POST.get("hero_tagline_right", company.hero_tagline_right).strip()
    company.hero_subtitle = request.POST.get("hero_subtitle", company.hero_subtitle).strip()
    company.hero_project_name = request.POST.get("hero_project_name", company.hero_project_name).strip()
    company.hero_project_details = request.POST.get("hero_project_details", company.hero_project_details).strip()
    company.hero_image_url = request.POST.get("hero_image_url", company.hero_image_url).strip()

    if request.FILES.get("hero_image"):
        company.hero_image = request.FILES["hero_image"]
    elif request.POST.get("remove_hero_image") == "1":
        if company.hero_image:
            company.hero_image.delete(save=False)
        company.hero_image = None
    company.save()

    about_hero.title = hero_title
    about_hero.subtitle = company.hero_subtitle
    about_hero.tagline_left = company.hero_tagline_left
    about_hero.tagline_right = company.hero_tagline_right
    about_hero.side_tagline = hero_side_tagline
    about_hero.save()

    messages.success(request, "About Hero banner updated successfully!")


def _save_company_story(request, company):
    company.title = request.POST.get("title", company.title).strip()
    company.tagline = request.POST.get("tagline", company.tagline).strip()
    company.story_paragraph_1 = request.POST.get("story_paragraph_1", "").strip()
    company.story_paragraph_2 = request.POST.get("story_paragraph_2", "").strip()
    company.story_paragraph_3 = request.POST.get("story_paragraph_3", "").strip()
    company.featured_image_url = request.POST.get("featured_image_url", "").strip()
    company.featured_image_caption = request.POST.get("featured_image_caption", "").strip()

    if request.FILES.get("featured_image"):
        company.featured_image = request.FILES["featured_image"]
    elif request.POST.get("remove_featured_image") == "1":
        if company.featured_image:
            company.featured_image.delete(save=False)
        company.featured_image = None

    company.save()
    messages.success(request, "Company story and overview updated successfully!")


def _save_founding_principles(request):
    row_ids = request.POST.getlist("row_id")
    row_deletes = request.POST.getlist("row_delete")
    titles = request.POST.getlist("title")
    descriptions = request.POST.getlist("description")
    icons = request.POST.getlist("icon")
    is_active_flags = request.POST.getlist("is_active")

    total_rows = max(len(row_ids), len(titles))
    for index in range(total_rows):
        row_id = row_ids[index] if index < len(row_ids) else None
        is_deleted = (row_deletes[index] == "1") if index < len(row_deletes) else False
        title = titles[index].strip() if index < len(titles) else ""
        description = descriptions[index].strip() if index < len(descriptions) else ""
        icon = icons[index].strip() if index < len(icons) else "shield"
        is_active = (is_active_flags[index] == "1") if index < len(is_active_flags) else True

        if row_id:
            if is_deleted:
                FoundingPrinciple.objects.filter(id=row_id).delete()
            else:
                FoundingPrinciple.objects.filter(id=row_id).update(
                    title=title,
                    description=description,
                    icon=icon,
                    order=index + 1,
                    is_active=is_active,
                )
        elif title and not is_deleted:
            FoundingPrinciple.objects.create(
                title=title,
                description=description,
                icon=icon,
                order=index + 1,
                is_active=is_active,
            )

    messages.success(request, "Founding principles saved successfully!")


def _save_vision_mission(request, company):
    company.vision_statement = request.POST.get("vision_statement", "").strip()
    company.vision_tagline = request.POST.get("vision_tagline", "").strip()
    company.mission_statement = request.POST.get("mission_statement", "").strip()
    company.mission_tagline = request.POST.get("mission_tagline", "").strip()
    company.save()
    messages.success(request, "Vision and mission statements saved successfully!")


def _save_milestones(request):
    row_ids = request.POST.getlist("row_id")
    row_deletes = request.POST.getlist("row_delete")
    years = request.POST.getlist("year")
    titles = request.POST.getlist("title")
    descriptions = request.POST.getlist("description")
    is_active_flags = request.POST.getlist("is_active")

    total_rows = max(len(row_ids), len(years))
    for index in range(total_rows):
        row_id = row_ids[index] if index < len(row_ids) else None
        is_deleted = (row_deletes[index] == "1") if index < len(row_deletes) else False
        year = years[index].strip() if index < len(years) else ""
        title = titles[index].strip() if index < len(titles) else ""
        description = descriptions[index].strip() if index < len(descriptions) else ""
        is_active = (is_active_flags[index] == "1") if index < len(is_active_flags) else True

        if row_id:
            if is_deleted:
                CompanyMilestone.objects.filter(id=row_id).delete()
            else:
                CompanyMilestone.objects.filter(id=row_id).update(
                    year=year,
                    title=title,
                    description=description,
                    order=index + 1,
                    is_active=is_active,
                )
        elif year and not is_deleted:
            CompanyMilestone.objects.create(
                year=year,
                title=title,
                description=description,
                order=index + 1,
                is_active=is_active,
            )

    messages.success(request, "Company milestones saved successfully!")


def _save_board_directors(request):
    row_ids = request.POST.getlist("row_id")
    row_deletes = request.POST.getlist("row_delete")
    names = request.POST.getlist("name")
    roles = request.POST.getlist("role")
    bios = request.POST.getlist("bio")
    photo_urls = request.POST.getlist("photo_url")
    is_active_flags = request.POST.getlist("is_active")

    total_rows = max(len(row_ids), len(names))
    for index in range(total_rows):
        row_id = row_ids[index] if index < len(row_ids) else None
        is_deleted = (row_deletes[index] == "1") if index < len(row_deletes) else False
        name = names[index].strip() if index < len(names) else ""
        role = roles[index].strip() if index < len(roles) else ""
        bio = bios[index].strip() if index < len(bios) else ""
        photo_url = photo_urls[index].strip() if index < len(photo_urls) else ""
        is_active = (is_active_flags[index] == "1") if index < len(is_active_flags) else True

        photo_file = request.FILES.get(f"photo_{row_id}") or request.FILES.get(f"photo_new_{index}")
        remove_photo = request.POST.get(f"remove_photo_{row_id}") == "1"

        if row_id:
            if is_deleted:
                BoardMember.objects.filter(id=row_id).delete()
            else:
                member = BoardMember.objects.filter(id=row_id).first()
                if member:
                    member.name = name
                    member.role = role
                    member.bio = bio
                    member.photo_url = photo_url
                    member.order = index + 1
                    member.is_active = is_active
                    if photo_file:
                        member.photo = photo_file
                    elif remove_photo:
                        if member.photo:
                            member.photo.delete(save=False)
                        member.photo = None
                    member.save()
        elif name and not is_deleted:
            member = BoardMember.objects.create(
                name=name,
                role=role,
                bio=bio,
                photo_url=photo_url,
                order=index + 1,
                is_active=is_active,
            )
            if photo_file:
                member.photo = photo_file
                member.save()

    messages.success(request, "Board of Directors saved successfully!")


def _save_leadership_members(request):
    row_ids = request.POST.getlist("row_id")
    row_deletes = request.POST.getlist("row_delete")
    names = request.POST.getlist("name")
    titles = request.POST.getlist("title")
    bios = request.POST.getlist("bio")
    photo_urls = request.POST.getlist("photo_url")
    is_active_flags = request.POST.getlist("is_active")

    total_rows = max(len(row_ids), len(names))
    for index in range(total_rows):
        row_id = row_ids[index] if index < len(row_ids) else None
        is_deleted = (row_deletes[index] == "1") if index < len(row_deletes) else False
        name = names[index].strip() if index < len(names) else ""
        title = titles[index].strip() if index < len(titles) else ""
        bio = bios[index].strip() if index < len(bios) else ""
        photo_url = photo_urls[index].strip() if index < len(photo_urls) else ""
        is_active = (is_active_flags[index] == "1") if index < len(is_active_flags) else True

        photo_file = request.FILES.get(f"photo_{row_id}") or request.FILES.get(f"photo_new_{index}")
        remove_photo = request.POST.get(f"remove_photo_{row_id}") == "1"

        if row_id:
            if is_deleted:
                LeadershipMember.objects.filter(id=row_id).delete()
            else:
                member = LeadershipMember.objects.filter(id=row_id).first()
                if member:
                    member.name = name
                    member.title = title
                    member.bio = bio
                    member.photo_url = photo_url
                    member.order = index + 1
                    member.is_active = is_active
                    if photo_file:
                        member.photo = photo_file
                    elif remove_photo:
                        if member.photo:
                            member.photo.delete(save=False)
                        member.photo = None
                    member.save()
        elif name and not is_deleted:
            member = LeadershipMember.objects.create(
                name=name,
                title=title,
                bio=bio,
                photo_url=photo_url,
                order=index + 1,
                is_active=is_active,
            )
            if photo_file:
                member.photo = photo_file
                member.save()

    messages.success(request, "Leadership team saved successfully!")


def _save_ownership_structure(request, company):
    try:
        company.ownership_promoter_percent = int(request.POST.get("ownership_promoter_percent", company.ownership_promoter_percent))
        company.ownership_public_percent = int(request.POST.get("ownership_public_percent", company.ownership_public_percent))
    except (ValueError, TypeError):
        pass

    company.ownership_description = request.POST.get("ownership_description", company.ownership_description).strip()
    company.save()
    messages.success(request, "Ownership structure saved successfully!")


def _save_governance_pillars(request):
    row_ids = request.POST.getlist("row_id")
    row_deletes = request.POST.getlist("row_delete")
    titles = request.POST.getlist("title")
    descriptions = request.POST.getlist("description")
    icons = request.POST.getlist("icon")
    is_active_flags = request.POST.getlist("is_active")

    total_rows = max(len(row_ids), len(titles))
    for index in range(total_rows):
        row_id = row_ids[index] if index < len(row_ids) else None
        is_deleted = (row_deletes[index] == "1") if index < len(row_deletes) else False
        title = titles[index].strip() if index < len(titles) else ""
        description = descriptions[index].strip() if index < len(descriptions) else ""
        icon = icons[index].strip() if index < len(icons) else "scale"
        is_active = (is_active_flags[index] == "1") if index < len(is_active_flags) else True

        if row_id:
            if is_deleted:
                GovernancePillar.objects.filter(id=row_id).delete()
            else:
                GovernancePillar.objects.filter(id=row_id).update(
                    title=title,
                    description=description,
                    icon=icon,
                    order=index + 1,
                    is_active=is_active,
                )
        elif title and not is_deleted:
            GovernancePillar.objects.create(
                title=title,
                description=description,
                icon=icon,
                order=index + 1,
                is_active=is_active,
            )

    messages.success(request, "Corporate governance pillars saved successfully!")


def _save_office_presence(request, site_settings):
    site_settings.registered_office = request.POST.get("registered_office", site_settings.registered_office).strip()
    site_settings.project_site = request.POST.get("project_site", site_settings.project_site).strip()
    site_settings.contact_number = request.POST.get("contact_number", site_settings.contact_number).strip()
    site_settings.contact_email = request.POST.get("contact_email", site_settings.contact_email).strip()
    site_settings.save()
    messages.success(request, "Registered office and project presence saved!")


def _build_about_context(request, company, site_settings, about_hero, active_tab):
    principles_queryset = FoundingPrinciple.objects.all().order_by("order")
    milestones_queryset = CompanyMilestone.objects.all().order_by("order")
    directors_queryset = BoardMember.objects.all().order_by("order")
    leadership_queryset = LeadershipMember.objects.all().order_by("order")
    governance_queryset = GovernancePillar.objects.all().order_by("order")
    slides_count = HeroSlide.objects.filter(page="about", is_active=True).count()

    context = admin.site.each_context(request)
    context.update({
        "title": "About Us Management",
        "company": company,
        "site_settings": site_settings,
        "about_hero": about_hero,
        "about_slides_count": slides_count,
        "active_tab": active_tab,
        "principles": principles_queryset,
        "milestones": milestones_queryset,
        "directors": directors_queryset,
        "leadership": leadership_queryset,
        "governance": governance_queryset,
    })
    return context
