from django.shortcuts import render, redirect
from django.contrib import admin, messages

from projects.models import (
    Project,
    ProjectSpecification,
    ProjectGalleryImage,
    ProjectHero,
    ProjectFlowStep,
)
from notices.models import Notice
from media_app.models import MediaArticle, GalleryImage
from investor.models import InvestorDocument
from contact.models import ContactSubmission
from about.models import (
    AboutCompany,
    FoundingPrinciple,
    CompanyMilestone,
    BoardMember,
    LeadershipMember,
    GovernancePillar,
)
from home.models import SiteSettings
from business.models import (
    BusinessOverview,
    BusinessPillar,
    BusinessArea,
)
from sustainability.models import (
    SustainabilityInitiative,
    SustainabilityGalleryItem,
    SustainabilityHero,
)


def dashboard_view(request):
    recent_messages = ContactSubmission.objects.order_by("-submitted_at")[:6]

    context = {
        **__import__("django.contrib.admin", fromlist=["site"]).site.each_context(request),
        "title": "Management Dashboard",
        "total_projects": Project.objects.count(),
        "active_projects": Project.objects.filter(is_active=True).count(),
        "total_notices": Notice.objects.count(),
        "active_notices": Notice.objects.filter(status="Active").count(),
        "total_articles": MediaArticle.objects.count(),
        "total_gallery": GalleryImage.objects.count(),
        "total_documents": InvestorDocument.objects.count(),
        "active_documents": InvestorDocument.objects.filter(is_active=True).count(),
        "total_messages": ContactSubmission.objects.count(),
        "new_messages": ContactSubmission.objects.filter(status="New").count(),
        "in_progress_messages": ContactSubmission.objects.filter(status="In Progress").count(),
        "resolved_messages": ContactSubmission.objects.filter(status="Resolved").count(),
        "recent_messages": recent_messages,
    }

    return render(request, "admin/dashboard.html", context)


def site_settings_view(request):
    settings_obj, _ = SiteSettings.objects.get_or_create(pk=1)

    if request.method == "POST":
        company_name = request.POST.get("company_name", "").strip()
        registered_office = request.POST.get("registered_office", "").strip()
        project_site = request.POST.get("project_site", "").strip()

        if company_name:
            settings_obj.company_name = company_name
        if registered_office:
            settings_obj.registered_office = registered_office
        if project_site:
            settings_obj.project_site = project_site

        if request.FILES.get("logo"):
            settings_obj.logo = request.FILES["logo"]
        elif request.POST.get("remove_logo") == "1":
            if settings_obj.logo:
                settings_obj.logo.delete(save=False)
            settings_obj.logo = None

        settings_obj.save()
        messages.success(request, "Site settings updated successfully!")
        return redirect("site-settings-view")

    context = {
        **__import__("django.contrib.admin", fromlist=["site"]).site.each_context(request),
        "title": "Site Settings",
        "settings": settings_obj,
    }
    return render(request, "admin/site_settings.html", context)


def about_view(request):
    company, _ = AboutCompany.objects.get_or_create(pk=1)
    site_settings, _ = SiteSettings.objects.get_or_create(pk=1)
    active_tab = request.GET.get("tab", "about-hero")

    if request.method == "POST":
        action = request.POST.get("action")
        active_tab = request.POST.get("tab", "about-hero")

        # 1. ABOUT HERO
        if action == "save_hero":
            company.hero_tagline_left = request.POST.get("hero_tagline_left", company.hero_tagline_left)
            company.hero_tagline_right = request.POST.get("hero_tagline_right", company.hero_tagline_right)
            company.hero_subtitle = request.POST.get("hero_subtitle", company.hero_subtitle)
            company.hero_project_name = request.POST.get("hero_project_name", company.hero_project_name)
            company.hero_project_label = request.POST.get("hero_project_label", company.hero_project_label)
            company.hero_project_location = request.POST.get("hero_project_location", company.hero_project_location)

            if request.FILES.get("hero_background_image"):
                company.hero_background_image = request.FILES["hero_background_image"]

            company.save()
            messages.success(request, "About Hero banner updated successfully!")

        # 2. WHO WE ARE
        elif action == "save_company":
            company.title = request.POST.get("title", company.title)
            company.paragraph_one = request.POST.get("paragraph_one", "")
            company.paragraph_two = request.POST.get("paragraph_two", "")
            company.paragraph_three = request.POST.get("paragraph_three", "")
            company.commitment_label = request.POST.get("commitment_label", company.commitment_label)
            company.commitment_line_one = request.POST.get("commitment_line_one", company.commitment_line_one)
            company.commitment_line_two = request.POST.get("commitment_line_two", company.commitment_line_two)
            company.commitment_line_three = request.POST.get("commitment_line_three", company.commitment_line_three)

            if request.FILES.get("image"):
                company.image = request.FILES["image"]
            elif request.POST.get("remove_image") == "1":
                if company.image:
                    company.image.delete(save=False)
                company.image = None

            company.save()
            messages.success(request, "Company story updated successfully!")

        # 3. FOUNDING PRINCIPLES (Batch)
        elif action == "save_principles_all":
            row_ids = request.POST.getlist("row_id")
            row_deletes = request.POST.getlist("row_delete")
            titles = request.POST.getlist("title")
            icons = request.POST.getlist("icon")
            descriptions = request.POST.getlist("description")

            for idx in range(len(titles)):
                r_id = row_ids[idx] if idx < len(row_ids) else None
                r_del = row_deletes[idx] if idx < len(row_deletes) else "0"
                t = titles[idx].strip()
                ic = icons[idx] if idx < len(icons) else "shield"
                desc = descriptions[idx] if idx < len(descriptions) else ""

                if r_id:
                    if r_del == "1":
                        FoundingPrinciple.objects.filter(id=r_id).delete()
                    else:
                        FoundingPrinciple.objects.filter(id=r_id).update(
                            title=t, icon=ic, description=desc, order=idx
                        )
                elif t and r_del != "1":
                    FoundingPrinciple.objects.create(
                        title=t, icon=ic, description=desc, order=idx
                    )

            messages.success(request, "Founding principles saved successfully!")

        # 4. VISION & MISSION
        elif action == "save_vision_mission":
            company.vision_title = request.POST.get("vision_title", company.vision_title)
            company.vision_text = request.POST.get("vision_text", "")
            company.mission_title = request.POST.get("mission_title", company.mission_title)
            company.mission_text = request.POST.get("mission_text", "")
            company.save()
            messages.success(request, "Vision & Mission updated successfully!")

        # 5. OUR HISTORY (MILESTONES - Batch)
        elif action == "save_milestones_all":
            row_ids = request.POST.getlist("row_id")
            row_deletes = request.POST.getlist("row_delete")
            years = request.POST.getlist("year")
            titles = request.POST.getlist("title")

            for idx in range(len(years)):
                r_id = row_ids[idx] if idx < len(row_ids) else None
                r_del = row_deletes[idx] if idx < len(row_deletes) else "0"
                y = years[idx].strip()
                t = titles[idx].strip() if idx < len(titles) else ""

                if r_id:
                    if r_del == "1":
                        CompanyMilestone.objects.filter(id=r_id).delete()
                    else:
                        CompanyMilestone.objects.filter(id=r_id).update(
                            year=y, title=t, order=idx
                        )
                elif (y or t) and r_del != "1":
                    CompanyMilestone.objects.create(year=y, title=t, order=idx)

            messages.success(request, "Milestones saved successfully!")

        # 6. BOARD OF DIRECTORS (Batch)
        elif action == "save_directors_all":
            row_ids = request.POST.getlist("row_id")
            row_deletes = request.POST.getlist("row_delete")
            names = request.POST.getlist("name")
            roles = request.POST.getlist("role")

            for idx in range(len(names)):
                r_id = row_ids[idx] if idx < len(row_ids) else None
                r_del = row_deletes[idx] if idx < len(row_deletes) else "0"
                n = names[idx].strip()
                r = roles[idx].strip() if idx < len(roles) else ""

                photo_file = request.FILES.get(f"photo_{r_id}") or request.FILES.get(f"photo_new_{idx}")

                if r_id:
                    if r_del == "1":
                        BoardMember.objects.filter(id=r_id).delete()
                    else:
                        obj = BoardMember.objects.filter(id=r_id).first()
                        if obj:
                            obj.name = n
                            obj.role = r
                            obj.order = idx
                            if photo_file:
                                obj.photo = photo_file
                            obj.save()
                elif (n or r) and r_del != "1":
                    obj = BoardMember.objects.create(name=n, role=r, order=idx)
                    if photo_file:
                        obj.photo = photo_file
                        obj.save()

            messages.success(request, "Board of Directors saved successfully!")

        # 7. LEADERSHIP (Batch)
        elif action == "save_leadership_all":
            row_ids = request.POST.getlist("row_id")
            row_deletes = request.POST.getlist("row_delete")
            titles = request.POST.getlist("title")
            descriptions = request.POST.getlist("description")

            for idx in range(len(titles)):
                r_id = row_ids[idx] if idx < len(row_ids) else None
                r_del = row_deletes[idx] if idx < len(row_deletes) else "0"
                t = titles[idx].strip()
                desc = descriptions[idx].strip() if idx < len(descriptions) else ""

                if r_id:
                    if r_del == "1":
                        LeadershipMember.objects.filter(id=r_id).delete()
                    else:
                        LeadershipMember.objects.filter(id=r_id).update(
                            title=t, description=desc, order=idx
                        )
                elif (t or desc) and r_del != "1":
                    LeadershipMember.objects.create(
                        title=t, description=desc, order=idx
                    )

            messages.success(request, "Leadership members saved successfully!")

        # 8. OWNERSHIP
        elif action == "save_ownership":
            company.ownership_promoter_percent = int(request.POST.get("ownership_promoter_percent", 80) or 80)
            company.ownership_public_percent = int(request.POST.get("ownership_public_percent", 20) or 20)
            company.ownership_description = request.POST.get("ownership_description", "")
            company.save()
            messages.success(request, "Ownership structure updated successfully!")

        # 9. GOVERNANCE (Batch)
        elif action == "save_governance_all":
            row_ids = request.POST.getlist("row_id")
            row_deletes = request.POST.getlist("row_delete")
            titles = request.POST.getlist("title")
            descriptions = request.POST.getlist("description")

            for idx in range(len(titles)):
                r_id = row_ids[idx] if idx < len(row_ids) else None
                r_del = row_deletes[idx] if idx < len(row_deletes) else "0"
                t = titles[idx].strip()
                desc = descriptions[idx].strip() if idx < len(descriptions) else ""

                if r_id:
                    if r_del == "1":
                        GovernancePillar.objects.filter(id=r_id).delete()
                    else:
                        GovernancePillar.objects.filter(id=r_id).update(
                            title=t, description=desc, order=idx
                        )
                elif (t or desc) and r_del != "1":
                    GovernancePillar.objects.create(
                        title=t, description=desc, order=idx
                    )

            messages.success(request, "Governance pillars saved successfully!")

        # 10. OUR PRESENCE (Locations)
        elif action == "save_presence":
            site_settings.registered_office = request.POST.get("registered_office", "")
            site_settings.project_site = request.POST.get("project_site", "")
            site_settings.save()
            messages.success(request, "Office and site locations updated successfully!")

        return redirect(f"/dashboard/about-us/?tab={active_tab}")

    context = admin.site.each_context(request)
    context["title"] = "Website Content / About Us"
    context["active_tab"] = active_tab
    context["company"] = company
    context["principles"] = FoundingPrinciple.objects.all().order_by("order")
    context["milestones"] = CompanyMilestone.objects.all().order_by("order")
    context["directors"] = BoardMember.objects.all().order_by("order")
    context["leadership"] = LeadershipMember.objects.all().order_by("order")
    context["governance"] = GovernancePillar.objects.all().order_by("order")
    context["site_settings"] = site_settings

    return render(request, "admin/about_view.html", context)


def business_view(request):
    overview, _ = BusinessOverview.objects.get_or_create(pk=1)
    active_tab = request.GET.get("tab", "overview")

    if request.method == "POST":
        action = request.POST.get("action")
        active_tab = request.POST.get("tab", "overview")

        # 1. OVERVIEW & CORE BUSINESS BLOCK
        if action == "save_overview":
            overview.title = request.POST.get("title", overview.title).strip()
            overview.description = request.POST.get("description", "").strip()
            overview.core_business_label = request.POST.get("core_business_label", overview.core_business_label).strip()
            overview.core_business_title = request.POST.get("core_business_title", overview.core_business_title).strip()
            overview.core_business_description = request.POST.get("core_business_description", "").strip()
            overview.image_url = request.POST.get("image_url", "").strip()

            if request.FILES.get("image"):
                overview.image = request.FILES["image"]
            elif request.POST.get("remove_image") == "1":
                if overview.image:
                    overview.image.delete(save=False)
                overview.image = None

            overview.save()
            messages.success(request, "Business overview updated successfully!")

        # 2. STRATEGIC PILLARS (Batch)
        elif action == "save_pillars_all":
            row_ids = request.POST.getlist("row_id")
            row_deletes = request.POST.getlist("row_delete")
            titles = request.POST.getlist("title")
            icons = request.POST.getlist("icon")
            descriptions = request.POST.getlist("description")

            for idx in range(len(titles)):
                r_id = row_ids[idx] if idx < len(row_ids) else None
                r_del = row_deletes[idx] if idx < len(row_deletes) else "0"
                t = titles[idx].strip()
                ic = icons[idx] if idx < len(icons) else "develop"
                desc = descriptions[idx].strip() if idx < len(descriptions) else ""
                
                # Checkbox status:
                is_active = (request.POST.get(f"is_active_{r_id}") == "1") if r_id else (request.POST.get(f"is_active_new_{idx}") == "1")

                if r_id:
                    if r_del == "1":
                        BusinessPillar.objects.filter(id=r_id).delete()
                    else:
                        BusinessPillar.objects.filter(id=r_id).update(
                            title=t, icon=ic, description=desc, order=idx + 1, is_active=is_active
                        )
                elif t and r_del != "1":
                    BusinessPillar.objects.create(
                        title=t, icon=ic, description=desc, order=idx + 1, is_active=is_active
                    )

            messages.success(request, "Strategic pillars saved successfully!")

        # 3. BUSINESS AREAS (Batch)
        elif action == "save_areas_all":
            row_ids = request.POST.getlist("row_id")
            row_deletes = request.POST.getlist("row_delete")
            titles = request.POST.getlist("title")
            icons = request.POST.getlist("icon")
            descriptions = request.POST.getlist("description")
            image_urls = request.POST.getlist("image_url")

            for idx in range(len(titles)):
                r_id = row_ids[idx] if idx < len(row_ids) else None
                r_del = row_deletes[idx] if idx < len(row_deletes) else "0"
                t = titles[idx].strip()
                ic = icons[idx] if idx < len(icons) else "hydropower"
                desc = descriptions[idx].strip() if idx < len(descriptions) else ""
                img_url = image_urls[idx].strip() if idx < len(image_urls) else ""
                
                is_active = (request.POST.get(f"is_active_{r_id}") == "1") if r_id else (request.POST.get(f"is_active_new_{idx}") == "1")
                img_file = request.FILES.get(f"image_{r_id}") or request.FILES.get(f"image_new_{idx}")

                if r_id:
                    if r_del == "1":
                        BusinessArea.objects.filter(id=r_id).delete()
                    else:
                        obj = BusinessArea.objects.filter(id=r_id).first()
                        if obj:
                            obj.title = t
                            obj.icon = ic
                            obj.description = desc
                            obj.image_url = img_url
                            obj.order = idx + 1
                            obj.is_active = is_active
                            if img_file:
                                obj.image = img_file
                            elif request.POST.get(f"remove_image_{r_id}") == "1":
                                if obj.image:
                                    obj.image.delete(save=False)
                                obj.image = None
                            obj.save()
                elif t and r_del != "1":
                    obj = BusinessArea.objects.create(
                        title=t, icon=ic, description=desc, image_url=img_url, order=idx + 1, is_active=is_active
                    )
                    if img_file:
                        obj.image = img_file
                        obj.save()

            messages.success(request, "Business areas saved successfully!")

        return redirect(f"/dashboard/business/?tab={active_tab}")

    context = admin.site.each_context(request)
    context["title"] = "Business Operations & Strategy"
    context["active_tab"] = active_tab
    context["overview"] = overview
    context["pillars"] = BusinessPillar.objects.all().order_by("order")
    context["areas"] = BusinessArea.objects.all().order_by("order")

    return render(request, "admin/business_view.html", context)


def projects_view(request):
    hero, _ = ProjectHero.objects.get_or_create(pk=1)
    project_id = request.GET.get("project_id")
    if project_id:
        project = Project.objects.filter(pk=project_id).first() or Project.objects.first()
    else:
        project = Project.objects.first()

    if not project:
        project = Project.objects.create(
            name="Luja Khola Hydropower Project",
            capacity="24.824 MW",
            location="Solukhumbu District",
        )

    active_tab = request.GET.get("tab", "details")

    if request.method == "POST":
        action = request.POST.get("action")
        active_tab = request.POST.get("tab", "details")
        p_id = request.POST.get("project_id", project.id)
        current_project = Project.objects.filter(pk=p_id).first() or project

        # 0. PROJECTS HERO BANNER
        if action == "save_hero":
            hero.title = request.POST.get("title", hero.title).strip()
            hero.subtitle = request.POST.get("subtitle", "").strip()
            hero.tagline = request.POST.get("tagline", hero.tagline).strip()
            hero.background_image_url = request.POST.get("background_image_url", "").strip()

            if request.FILES.get("background_image"):
                hero.background_image = request.FILES["background_image"]
            elif request.POST.get("remove_image") == "1":
                if hero.background_image:
                    hero.background_image.delete(save=False)
                hero.background_image = None

            hero.save()
            messages.success(request, "Projects Hero banner updated successfully!")
            return redirect(f"/dashboard/projects/?project_id={current_project.id}&tab=hero")

        # 1. CORE PROJECT DETAILS
        elif action == "save_details":
            current_project.name = request.POST.get("name", current_project.name).strip()
            slug_val = request.POST.get("slug", "").strip()
            if slug_val:
                current_project.slug = slug_val
            current_project.status = request.POST.get("status", current_project.status)
            current_project.capacity = request.POST.get("capacity", current_project.capacity).strip()
            current_project.location = request.POST.get("location", current_project.location).strip()
            current_project.description = request.POST.get("description", "").strip()
            current_project.image_caption = request.POST.get("image_caption", "").strip()
            current_project.featured_image_url = request.POST.get("featured_image_url", "").strip()
            current_project.is_active = (request.POST.get("is_active") == "1")

            if request.FILES.get("featured_image"):
                current_project.featured_image = request.FILES["featured_image"]
            elif request.POST.get("remove_image") == "1":
                if current_project.featured_image:
                    current_project.featured_image.delete(save=False)
                current_project.featured_image = None

            current_project.save()
            messages.success(request, f"{current_project.name} details updated successfully!")

        # 2. TECHNICAL SPECIFICATIONS (Batch)
        elif action == "save_specs_all":
            row_ids = request.POST.getlist("row_id")
            row_deletes = request.POST.getlist("row_delete")
            parameters = request.POST.getlist("parameter")
            details_list = request.POST.getlist("details")
            columns = request.POST.getlist("column")

            for idx in range(len(parameters)):
                r_id = row_ids[idx] if idx < len(row_ids) else None
                r_del = row_deletes[idx] if idx < len(row_deletes) else "0"
                param = parameters[idx].strip()
                det = details_list[idx].strip() if idx < len(details_list) else ""
                col = columns[idx] if idx < len(columns) else "left"

                if r_id:
                    if r_del == "1":
                        ProjectSpecification.objects.filter(id=r_id, project=current_project).delete()
                    else:
                        ProjectSpecification.objects.filter(id=r_id, project=current_project).update(
                            parameter=param, details=det, column=col, order=idx + 1
                        )
                elif param and r_del != "1":
                    ProjectSpecification.objects.create(
                        project=current_project, parameter=param, details=det, column=col, order=idx + 1
                    )

            messages.success(request, f"Technical specifications for {current_project.name} saved successfully!")

        # 3. PROCESS FLOW DIAGRAM STEPS (Batch)
        elif action == "save_flow_steps":
            step_ids = request.POST.getlist("step_id")
            titles = request.POST.getlist("step_title")
            lines_one = request.POST.getlist("line_one")
            lines_two = request.POST.getlist("line_two")

            for idx in range(len(titles)):
                s_id = step_ids[idx] if idx < len(step_ids) else None
                t = titles[idx].strip()
                l1 = lines_one[idx].strip() if idx < len(lines_one) else ""
                l2 = lines_two[idx].strip() if idx < len(lines_two) else ""

                if s_id:
                    ProjectFlowStep.objects.filter(id=s_id, project=current_project).update(
                        title=t, line_one=l1, line_two=l2, order=idx + 1
                    )
                elif t:
                    ProjectFlowStep.objects.create(
                        project=current_project, step_number=idx + 1, title=t, line_one=l1, line_two=l2, order=idx + 1
                    )

            messages.success(request, f"Flow schematic diagram steps for {current_project.name} saved successfully!")

        # 4. PROJECT GALLERY (Batch)
        elif action == "save_gallery_all":
            row_ids = request.POST.getlist("row_id")
            row_deletes = request.POST.getlist("row_delete")
            captions = request.POST.getlist("caption")
            image_urls = request.POST.getlist("image_url")

            for idx in range(len(captions)):
                r_id = row_ids[idx] if idx < len(row_ids) else None
                r_del = row_deletes[idx] if idx < len(row_deletes) else "0"
                cap = captions[idx].strip()
                img_url = image_urls[idx].strip() if idx < len(image_urls) else ""
                img_file = request.FILES.get(f"image_{r_id}") or request.FILES.get(f"image_new_{idx}")

                if r_id:
                    if r_del == "1":
                        ProjectGalleryImage.objects.filter(id=r_id, project=current_project).delete()
                    else:
                        obj = ProjectGalleryImage.objects.filter(id=r_id, project=current_project).first()
                        if obj:
                            obj.caption = cap
                            obj.image_url = img_url
                            obj.order = idx + 1
                            if img_file:
                                obj.image = img_file
                            elif request.POST.get(f"remove_image_{r_id}") == "1":
                                if obj.image:
                                    obj.image.delete(save=False)
                                obj.image = None
                            obj.save()
                elif (cap or img_url or img_file) and r_del != "1":
                    obj = ProjectGalleryImage.objects.create(
                        project=current_project, caption=cap, image_url=img_url, order=idx + 1
                    )
                    if img_file:
                        obj.image = img_file
                        obj.save()

            messages.success(request, f"Gallery images for {current_project.name} saved successfully!")

        return redirect(f"/dashboard/projects/?project_id={current_project.id}&tab={active_tab}")

    context = admin.site.each_context(request)
    context["title"] = "Projects Portfolio"
    context["active_tab"] = active_tab
    context["hero"] = hero
    context["all_projects"] = Project.objects.all().order_by("order", "name")
    context["project"] = project
    context["specs_left"] = project.specifications.filter(column="left").order_by("order")
    context["specs_right"] = project.specifications.filter(column="right").order_by("order")
    context["all_specs"] = project.specifications.all().order_by("column", "order")
    context["flow_steps"] = project.flow_steps.all().order_by("order", "step_number")
    context["gallery"] = project.gallery.all().order_by("order")

    return render(request, "admin/projects_view.html", context)


def sustainability_view(request):
    active_tab = request.GET.get("tab", "initiatives")
    hero, _ = SustainabilityHero.objects.get_or_create(pk=1)

    if request.method == "POST":
        action = request.POST.get("action")

        # 1. HERO & QUOTE
        if action == "save_hero":
            hero.title = request.POST.get("title", hero.title).strip()
            hero.subtitle = request.POST.get("subtitle", hero.subtitle).strip()
            hero.tagline = request.POST.get("tagline", hero.tagline).strip()
            hero.side_tagline = request.POST.get("side_tagline", hero.side_tagline).strip()
            hero.quote_text = request.POST.get("quote_text", hero.quote_text).strip()
            hero.background_image_url = request.POST.get("background_image_url", "").strip()

            if "background_image" in request.FILES:
                hero.background_image = request.FILES["background_image"]
            elif request.POST.get("remove_background_image") == "1":
                if hero.background_image:
                    hero.background_image.delete(save=False)
                hero.background_image = None

            hero.save()
            messages.success(request, "Sustainability Hero Banner & Corporate Quote saved successfully!")

        # 2. INITIATIVES (Batch)
        elif action == "save_initiatives_all":
            row_ids = request.POST.getlist("row_id")
            row_deletes = request.POST.getlist("row_delete")
            titles = request.POST.getlist("title")
            descriptions = request.POST.getlist("description")
            icons = request.POST.getlist("icon")
            is_actives = request.POST.getlist("is_active")

            for idx in range(len(titles)):
                r_id = row_ids[idx] if idx < len(row_ids) else None
                r_del = row_deletes[idx] if idx < len(row_deletes) else "0"
                t = titles[idx].strip()
                desc = descriptions[idx].strip() if idx < len(descriptions) else ""
                icon = icons[idx].strip() if idx < len(icons) else "environment"
                active = (is_actives[idx] == "1") if idx < len(is_actives) else True

                if r_id:
                    if r_del == "1":
                        SustainabilityInitiative.objects.filter(id=r_id).delete()
                    else:
                        SustainabilityInitiative.objects.filter(id=r_id).update(
                            title=t,
                            description=desc,
                            icon=icon,
                            order=idx + 1,
                            is_active=active,
                        )
                elif t and r_del != "1":
                    SustainabilityInitiative.objects.create(
                        title=t,
                        description=desc,
                        icon=icon,
                        order=idx + 1,
                        is_active=active,
                    )

            messages.success(request, "Sustainability initiatives saved successfully!")

        # 3. GALLERY (Batch)
        elif action == "save_gallery_all":
            row_ids = request.POST.getlist("row_id")
            row_deletes = request.POST.getlist("row_delete")
            titles = request.POST.getlist("title")
            subtitles = request.POST.getlist("subtitle")
            alt_texts = request.POST.getlist("alt_text")
            image_urls = request.POST.getlist("image_url")
            is_actives = request.POST.getlist("is_active")

            for idx in range(len(titles)):
                r_id = row_ids[idx] if idx < len(row_ids) else None
                r_del = row_deletes[idx] if idx < len(row_deletes) else "0"
                t = titles[idx].strip()
                sub = subtitles[idx].strip() if idx < len(subtitles) else ""
                alt = alt_texts[idx].strip() if idx < len(alt_texts) else ""
                img_url = image_urls[idx].strip() if idx < len(image_urls) else ""
                active = (is_actives[idx] == "1") if idx < len(is_actives) else True
                img_file = request.FILES.get(f"image_{r_id}") or request.FILES.get(f"image_new_{idx}")

                if r_id:
                    if r_del == "1":
                        SustainabilityGalleryItem.objects.filter(id=r_id).delete()
                    else:
                        obj = SustainabilityGalleryItem.objects.filter(id=r_id).first()
                        if obj:
                            obj.title = t
                            obj.subtitle = sub
                            obj.alt_text = alt
                            obj.image_url = img_url
                            obj.order = idx + 1
                            obj.is_active = active
                            if img_file:
                                obj.image = img_file
                            elif request.POST.get(f"remove_image_{r_id}") == "1":
                                if obj.image:
                                    obj.image.delete(save=False)
                                obj.image = None
                            obj.save()
                elif (t or img_url or img_file) and r_del != "1":
                    obj = SustainabilityGalleryItem.objects.create(
                        title=t or "Gallery Item",
                        subtitle=sub,
                        alt_text=alt,
                        image_url=img_url,
                        order=idx + 1,
                        is_active=active,
                    )
                    if img_file:
                        obj.image = img_file
                        obj.save()

            messages.success(request, "Sustainability photo impact gallery saved successfully!")

        return redirect(f"/dashboard/sustainability/?tab={active_tab}")

    context = admin.site.each_context(request)
    context["title"] = "Sustainability Settings"
    context["active_tab"] = active_tab
    context["hero"] = hero
    context["initiatives"] = SustainabilityInitiative.objects.all().order_by("order")
    context["gallery"] = SustainabilityGalleryItem.objects.all().order_by("order")
    context["icon_choices"] = SustainabilityInitiative.ICON_CHOICES

    return render(request, "admin/sustainability_view.html", context)

