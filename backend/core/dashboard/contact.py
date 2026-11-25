import json
from django.shortcuts import render, redirect
from django.contrib import admin, messages

from contact.models import (
    ContactSubmission,
    ContactOfficeCard,
    ContactPageSettings,
    DepartmentDirectory,
    ContactFAQ,
    OfficeLocation,
)
from home.models import SiteSettings, PageHeroHeader, HeroSlide


def contact_view(request):
    site_settings = SiteSettings.objects.first()
    if not site_settings:
        site_settings = SiteSettings.objects.create()

    contact_hero = PageHeroHeader.objects.filter(page="contact").first()
    if not contact_hero:
        contact_hero = PageHeroHeader.objects.create(
            page="contact",
            title="Contact Us",
            subtitle="We are here to answer your questions, explore collaboration, and stay connected.",
            tagline_left="Get In Touch",
            tagline_right="Silk Power Limited",
        )

    page_settings = ContactPageSettings.objects.first()
    if not page_settings:
        page_settings = ContactPageSettings.objects.create()
    active_tab = request.GET.get("tab", "global")

    if request.method == "POST":
        action = request.POST.get("action")
        active_tab = request.POST.get("tab", "global")

        if action == "save_global_contact":
            _save_shared_contact(request, site_settings)
        elif action == "save_navbar_contact":
            _save_navbar_contact(request, site_settings)
        elif action == "save_contact_hero":
            _save_contact_hero(request, contact_hero)
        elif action == "save_offices_all":
            _save_office_cards(request)
        elif action == "save_directory_all":
            _save_department_directory(request, page_settings)
        elif action == "save_locations_all":
            _save_map_locations(request)
        elif action == "save_faqs_all":
            _save_contact_faqs(request)
        elif action == "save_messages_status":
            _save_message_statuses(request)

        return redirect(f"/dashboard/contact/?tab={active_tab}")

    context = _build_contact_context(
        request=request,
        site_settings=site_settings,
        contact_hero=contact_hero,
        page_settings=page_settings,
        active_tab=active_tab,
    )
    return render(request, "admin/contact_view.html", context)


def _save_shared_contact(request, site_settings):
    registered_office = request.POST.get("registered_office", "").strip()
    project_site = request.POST.get("project_site", "").strip()

    if registered_office:
        site_settings.registered_office = registered_office
    if project_site:
        site_settings.project_site = project_site

    site_settings.contact_number = request.POST.get("contact_number", "").strip()
    site_settings.contact_email = request.POST.get("contact_email", "").strip()
    site_settings.linkedin_url = request.POST.get("linkedin_url", "").strip()
    site_settings.facebook_url = request.POST.get("facebook_url", "").strip()
    site_settings.youtube_url = request.POST.get("youtube_url", "").strip()
    site_settings.x_twitter_url = request.POST.get("x_twitter_url", "").strip()

    site_settings.save()
    messages.success(request, "Shared contact lines, addresses, and social channels saved!")


def _save_navbar_contact(request, site_settings):
    site_settings.phone_number = request.POST.get("phone_number", "").strip()
    site_settings.email_address = request.POST.get("email_address", "").strip()
    site_settings.save()
    messages.success(request, "Navbar top-bar contact numbers saved!")


def _save_contact_hero(request, contact_hero):
    contact_hero.title = request.POST.get("title", "").strip() or "Contact Us"
    contact_hero.subtitle = request.POST.get("subtitle", "").strip()
    contact_hero.tagline_left = request.POST.get("tagline_left", "").strip()
    contact_hero.tagline_right = request.POST.get("tagline_right", "").strip()
    contact_hero.side_tagline = request.POST.get("side_tagline", "").strip()
    contact_hero.save()
    messages.success(request, "Contact hero banner text updated!")


def _save_office_cards(request):
    row_ids = request.POST.getlist("row_id")
    row_deletes = request.POST.getlist("row_delete")
    office_types = request.POST.getlist("office_type")
    badges = request.POST.getlist("badge")
    icons = request.POST.getlist("icon")
    addresses = request.POST.getlist("address")
    phones = request.POST.getlist("phone")
    emails = request.POST.getlist("email")
    hours = request.POST.getlist("hours")
    is_active_flags = request.POST.getlist("is_active")

    total_rows = max(len(row_ids), len(office_types))
    for index in range(total_rows):
        row_id = row_ids[index] if index < len(row_ids) else None
        is_deleted = (row_deletes[index] == "1") if index < len(row_deletes) else False
        office_type = office_types[index].strip() if index < len(office_types) else ""
        badge = badges[index].strip() if index < len(badges) else ""
        icon = icons[index].strip() if index < len(icons) else "office"
        address = addresses[index].strip() if index < len(addresses) else ""
        phone = phones[index].strip() if index < len(phones) else ""
        email = emails[index].strip() if index < len(emails) else ""
        business_hours = hours[index].strip() if index < len(hours) else ""
        is_active = (is_active_flags[index] == "1") if index < len(is_active_flags) else True

        if row_id:
            if is_deleted:
                ContactOfficeCard.objects.filter(id=row_id).delete()
            else:
                ContactOfficeCard.objects.filter(id=row_id).update(
                    office_type=office_type,
                    badge=badge,
                    icon=icon,
                    address=address,
                    phone=phone,
                    email=email,
                    hours=business_hours,
                    is_active=is_active,
                    order=index + 1,
                )
        elif office_type and not is_deleted:
            ContactOfficeCard.objects.create(
                office_type=office_type,
                badge=badge,
                icon=icon,
                address=address,
                phone=phone,
                email=email,
                hours=business_hours,
                is_active=is_active,
                order=index + 1,
            )

    messages.success(request, "Office cards saved successfully!")


def _save_department_directory(request, page_settings):
    page_settings.directory_title = request.POST.get("directory_title", "").strip() or "Direct Department Directory"
    page_settings.directory_subtitle = request.POST.get("directory_subtitle", "").strip()
    page_settings.response_badge = request.POST.get("response_badge", "").strip()
    page_settings.save()

    row_ids = request.POST.getlist("row_id")
    row_deletes = request.POST.getlist("row_delete")
    names = request.POST.getlist("name")
    purposes = request.POST.getlist("purpose")
    emails = request.POST.getlist("email")
    is_active_flags = request.POST.getlist("is_active")

    total_rows = max(len(row_ids), len(names))
    for index in range(total_rows):
        row_id = row_ids[index] if index < len(row_ids) else None
        is_deleted = (row_deletes[index] == "1") if index < len(row_deletes) else False
        name = names[index].strip() if index < len(names) else ""
        purpose = purposes[index].strip() if index < len(purposes) else ""
        email = emails[index].strip() if index < len(emails) else ""
        is_active = (is_active_flags[index] == "1") if index < len(is_active_flags) else True

        if row_id:
            if is_deleted:
                DepartmentDirectory.objects.filter(id=row_id).delete()
            else:
                DepartmentDirectory.objects.filter(id=row_id).update(
                    name=name,
                    purpose=purpose,
                    email=email,
                    is_active=is_active,
                    order=index + 1,
                )
        elif name and not is_deleted:
            DepartmentDirectory.objects.create(
                name=name,
                purpose=purpose,
                email=email,
                is_active=is_active,
                order=index + 1,
            )

    messages.success(request, "Department directory saved successfully!")


def _save_map_locations(request):
    row_ids = request.POST.getlist("row_id")
    row_deletes = request.POST.getlist("row_delete")
    location_ids = request.POST.getlist("location_id")
    names = request.POST.getlist("name")
    districts = request.POST.getlist("district")
    coords_list = request.POST.getlist("coords")
    elevations = request.POST.getlist("elevation")
    accesses = request.POST.getlist("access")
    visiting_notes = request.POST.getlist("visiting_notes")
    is_active_flags = request.POST.getlist("is_active")

    total_rows = max(len(row_ids), len(names))
    for index in range(total_rows):
        row_id = row_ids[index] if index < len(row_ids) else None
        is_deleted = (row_deletes[index] == "1") if index < len(row_deletes) else False
        location_id = location_ids[index].strip() if index < len(location_ids) else ""
        name = names[index].strip() if index < len(names) else ""
        district = districts[index].strip() if index < len(districts) else ""
        coords = coords_list[index].strip() if index < len(coords_list) else ""
        elevation = elevations[index].strip() if index < len(elevations) else ""
        access = accesses[index].strip() if index < len(accesses) else ""
        visiting_note = visiting_notes[index].strip() if index < len(visiting_notes) else ""
        is_active = (is_active_flags[index] == "1") if index < len(is_active_flags) else True

        if row_id:
            if is_deleted:
                OfficeLocation.objects.filter(id=row_id).delete()
            else:
                OfficeLocation.objects.filter(id=row_id).update(
                    location_id=location_id,
                    name=name,
                    district=district,
                    coords=coords,
                    elevation=elevation,
                    access=access,
                    visiting_notes=visiting_note,
                    is_active=is_active,
                    order=index + 1,
                )
        elif name and not is_deleted:
            if not location_id:
                location_id = name.lower().replace(" ", "_")[:50]
            OfficeLocation.objects.create(
                location_id=location_id,
                name=name,
                district=district,
                coords=coords,
                elevation=elevation,
                access=access,
                visiting_notes=visiting_note,
                is_active=is_active,
                order=index + 1,
            )

    messages.success(request, "Office map locations saved successfully!")


def _save_contact_faqs(request):
    row_ids = request.POST.getlist("row_id")
    row_deletes = request.POST.getlist("row_delete")
    questions = request.POST.getlist("question")
    answers = request.POST.getlist("answer")
    is_active_flags = request.POST.getlist("is_active")

    total_rows = max(len(row_ids), len(questions))
    for index in range(total_rows):
        row_id = row_ids[index] if index < len(row_ids) else None
        is_deleted = (row_deletes[index] == "1") if index < len(row_deletes) else False
        question = questions[index].strip() if index < len(questions) else ""
        answer = answers[index].strip() if index < len(answers) else ""
        is_active = (is_active_flags[index] == "1") if index < len(is_active_flags) else True

        if row_id:
            if is_deleted:
                ContactFAQ.objects.filter(id=row_id).delete()
            else:
                ContactFAQ.objects.filter(id=row_id).update(
                    question=question,
                    answer=answer,
                    is_active=is_active,
                    order=index + 1,
                )
        elif question and not is_deleted:
            ContactFAQ.objects.create(
                question=question,
                answer=answer,
                is_active=is_active,
                order=index + 1,
            )

    messages.success(request, "Contact FAQs saved successfully!")


def _save_message_statuses(request):
    message_ids = request.POST.getlist("msg_id")
    for message_id in message_ids:
        status_value = request.POST.get(f"status_{message_id}")
        if status_value in {"New", "In Progress", "Resolved"}:
            ContactSubmission.objects.filter(id=message_id).update(status=status_value)
    messages.success(request, "Inquiry statuses updated successfully!")


def _build_contact_context(request, site_settings, contact_hero, page_settings, active_tab):
    offices_queryset = ContactOfficeCard.objects.all().order_by("order")
    departments_queryset = DepartmentDirectory.objects.all().order_by("order")
    locations_queryset = OfficeLocation.objects.all().order_by("order")
    faqs_queryset = ContactFAQ.objects.all().order_by("order")
    messages_queryset = ContactSubmission.objects.all().order_by("-submitted_at")
    slides_count = HeroSlide.objects.filter(page="contact", is_active=True).count()

    offices_data = [
        {
            "id": str(office.id),
            "office_type": office.office_type,
            "badge": office.badge,
            "icon": office.icon,
            "address": office.address,
            "phone": office.phone,
            "email": office.email,
            "hours": office.hours,
            "is_active": office.is_active,
            "deleted": False,
        }
        for office in offices_queryset
    ]

    directory_settings_data = {
        "directory_title": page_settings.directory_title,
        "directory_subtitle": page_settings.directory_subtitle,
        "response_badge": page_settings.response_badge,
    }

    departments_data = [
        {
            "id": str(item.id),
            "name": item.name,
            "purpose": item.purpose,
            "email": item.email,
            "is_active": item.is_active,
            "deleted": False,
        }
        for item in departments_queryset
    ]

    locations_data = [
        {
            "id": str(location.id),
            "location_id": location.location_id,
            "name": location.name,
            "district": location.district,
            "coords": location.coords,
            "elevation": location.elevation,
            "access": location.access,
            "visiting_notes": location.visiting_notes,
            "is_active": location.is_active,
            "deleted": False,
        }
        for location in locations_queryset
    ]

    faqs_data = [
        {
            "id": str(faq.id),
            "question": faq.question,
            "answer": faq.answer,
            "is_active": faq.is_active,
            "deleted": False,
        }
        for faq in faqs_queryset
    ]

    context = admin.site.each_context(request)
    context.update({
        "title": "Contact Settings & Inquiries",
        "active_tab": active_tab,
        "site_settings": site_settings,
        "contact_hero": contact_hero,
        "contact_slides_count": slides_count,
        "page_settings": page_settings,
        "offices": offices_queryset,
        "departments": departments_queryset,
        "locations": locations_queryset,
        "faqs": faqs_queryset,
        "submissions": messages_queryset,
        "total_messages": messages_queryset.count(),
        "new_messages": messages_queryset.filter(status="New").count(),
        "in_progress_messages": messages_queryset.filter(status="In Progress").count(),
        "resolved_messages": messages_queryset.filter(status="Resolved").count(),
        "icon_choices": ContactOfficeCard.ICON_CHOICES,
        "offices_json": json.dumps(offices_data),
        "directory_settings_json": json.dumps(directory_settings_data),
        "departments_json": json.dumps(departments_data),
        "locations_json": json.dumps(locations_data),
        "faqs_json": json.dumps(faqs_data),
    })
    return context
