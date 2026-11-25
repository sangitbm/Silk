import json
from django.db import IntegrityError
from django.shortcuts import render, redirect
from django.contrib import admin, messages
from django.utils.dateparse import parse_date

from notices.models import (
    Notice,
    NoticeAgenda,
    NoticeSubscriber,
    NoticePageSettings,
    NoticeCategory,
)
from home.models import PageHeroHeader, HeroSlide


def notices_view(request):
    notices_hero = PageHeroHeader.objects.filter(page="notices").first()
    if not notices_hero:
        notices_hero = PageHeroHeader.objects.create(
            page="notices",
            title="Notices & Announcements",
            subtitle=(
                "Official statutory filings, corporate announcements, annual general meeting "
                "circulars, and public procurement tenders."
            ),
            tagline_left="Regulatory & Corporate",
            tagline_right="Silk Power Limited",
            side_tagline="Transparency\nGovernance\nIntegrity",
        )
    page_settings = NoticePageSettings.objects.first()
    if not page_settings:
        page_settings = NoticePageSettings.objects.create()
    active_tab = request.GET.get("tab", "notices")
    if active_tab not in ("notices", "hero", "settings", "subscribers"):
        active_tab = "notices"

    if request.method == "POST":
        action = request.POST.get("action")
        active_tab = request.POST.get("tab", active_tab)

        if action == "save_notice":
            _save_notice(request)
        elif action == "delete_notice":
            _delete_notice(request)
        elif action == "add_category":
            _add_category(request)
        elif action == "delete_category":
            _delete_category(request)
        elif action == "save_notices_hero":
            _save_notices_hero(request, notices_hero)
        elif action == "save_notice_settings":
            _save_notice_settings(request, page_settings)
        elif action == "save_subscribers_all":
            _save_subscribers(request)

        return redirect(f"/dashboard/notices/?tab={active_tab}")

    context = _build_notices_context(request, notices_hero, page_settings, active_tab)
    return render(request, "admin/notices_view.html", context)


def _save_notice(request):
    notice_id = request.POST.get("notice_id", "").strip()
    title = request.POST.get("title", "").strip()
    slug = request.POST.get("slug", "").strip()
    category_name = (request.POST.get("category", "Corporate & AGM").strip() or "Corporate & AGM")[:100]
    category_object = NoticeCategory.objects.filter(name=category_name).first()
    if not category_object:
        category_object = NoticeCategory.objects.create(name=category_name)
    published_raw = request.POST.get("published_date", "").strip()
    published_date = parse_date(published_raw) if published_raw else None
    reference_number = request.POST.get("reference_number", "").strip()
    status = request.POST.get("status", "Active").strip()
    if status not in {c[0] for c in Notice.STATUS_CHOICES}:
        status = "Active"
    urgent = request.POST.get("urgent") == "1"
    summary = request.POST.get("summary", "").strip()
    meeting_time = request.POST.get("meeting_time", "").strip()
    venue = request.POST.get("venue", "").strip()
    book_closure_note = request.POST.get("book_closure_note", "").strip()
    signatory = request.POST.get("signatory", "").strip()
    officer = request.POST.get("officer", "").strip()

    if not title or not summary or not published_date:
        messages.error(request, "Title, Published Date, and Summary are required.")
        return

    notice = Notice.objects.filter(id=notice_id).first() if notice_id else Notice()
    notice.title = title
    notice.slug = slug
    notice.category = category_object
    notice.published_date = published_date
    notice.reference_number = reference_number
    notice.status = status
    notice.urgent = urgent
    notice.summary = summary
    notice.meeting_time = meeting_time
    notice.venue = venue
    notice.book_closure_note = book_closure_note
    notice.signatory = signatory
    notice.officer = officer

    if request.FILES.get("document"):
        notice.document = request.FILES["document"]
    elif request.POST.get("remove_document") == "1":
        if notice.document:
            notice.document.delete(save=False)
        notice.document = None

    try:
        notice.save()
    except IntegrityError:
        messages.error(request, "A notice with that URL slug already exists. Choose a unique slug or leave it blank.")
        return

    agenda_ids = request.POST.getlist("agenda_id")
    agenda_deletes = request.POST.getlist("agenda_delete")
    agenda_texts = request.POST.getlist("agenda_text")
    total_agendas = max(len(agenda_ids), len(agenda_texts))
    order_counter = 1

    for index in range(total_agendas):
        agenda_id = agenda_ids[index] if index < len(agenda_ids) else ""
        is_deleted = agenda_deletes[index] == "1" if index < len(agenda_deletes) else False
        agenda_text = agenda_texts[index].strip() if index < len(agenda_texts) else ""

        if agenda_id:
            if is_deleted or not agenda_text:
                NoticeAgenda.objects.filter(id=agenda_id, notice=notice).delete()
            else:
                NoticeAgenda.objects.filter(id=agenda_id, notice=notice).update(
                    text=agenda_text,
                    order=order_counter,
                )
                order_counter += 1
        elif agenda_text and not is_deleted:
            NoticeAgenda.objects.create(
                notice=notice,
                text=agenda_text,
                order=order_counter,
            )
            order_counter += 1

    messages.success(request, f'Notice "{notice.title}" saved successfully!')


def _delete_notice(request):
    notice_id = request.POST.get("notice_id", "").strip()
    notice = Notice.objects.filter(id=notice_id).first() if notice_id else None
    if notice:
        title = notice.title
        if notice.document:
            notice.document.delete(save=False)
        notice.delete()
        messages.success(request, f'Notice "{title}" deleted.')


def _add_category(request):
    category_name = request.POST.get("category_name", "").strip()[:100]
    if category_name:
        category = NoticeCategory.objects.filter(name=category_name).first()
        if category:
            messages.info(request, f'Category "{category_name}" already exists.')
        else:
            NoticeCategory.objects.create(name=category_name)
            messages.success(request, f'Category "{category_name}" added successfully!')
    else:
        messages.error(request, "Category name cannot be empty.")


def _delete_category(request):
    category_id = request.POST.get("category_id", "").strip()
    category_name = request.POST.get("category_name", "").strip()
    category = None
    if category_id:
        category = NoticeCategory.objects.filter(id=category_id).first()
    elif category_name:
        category = NoticeCategory.objects.filter(name=category_name).first()

    if category:
        name = category.name
        category.delete()
        messages.success(request, f'Category "{name}" removed successfully.')
    else:
        messages.error(request, "Category not found.")


def _save_notices_hero(request, notices_hero):
    notices_hero.tagline_left = request.POST.get("tagline_left", "").strip()
    notices_hero.tagline_right = request.POST.get("tagline_right", "").strip()
    notices_hero.title = request.POST.get("title", "").strip() or "Notices & Announcements"
    notices_hero.subtitle = request.POST.get("subtitle", "").strip()
    notices_hero.side_tagline = request.POST.get("side_tagline", "").strip()
    notices_hero.save()
    messages.success(request, "Notices hero banner text updated!")


def _save_notice_settings(request, page_settings):
    page_settings.alert_eyebrow = request.POST.get("alert_eyebrow", "").strip()
    page_settings.alert_title = request.POST.get("alert_title", "").strip() or "Notice & Regulatory Alert Service"
    page_settings.alert_description = request.POST.get("alert_description", "").strip()
    page_settings.alert_privacy_note = request.POST.get("alert_privacy_note", "").strip()

    page_settings.desk_title = request.POST.get("desk_title", "").strip() or "Notice Verification Desk"
    page_settings.desk_subtitle = request.POST.get("desk_subtitle", "").strip()
    page_settings.desk_description = request.POST.get("desk_description", "").strip()
    page_settings.desk_email = request.POST.get("desk_email", "").strip()
    page_settings.desk_hotline = request.POST.get("desk_hotline", "").strip()
    page_settings.desk_location = request.POST.get("desk_location", "").strip()

    page_settings.letterhead_company = request.POST.get("letterhead_company", "").strip() or "Silk Power Limited"
    page_settings.letterhead_address = request.POST.get("letterhead_address", "").strip()
    page_settings.letterhead_registration = request.POST.get("letterhead_registration", "").strip()
    page_settings.letterhead_email = request.POST.get("letterhead_email", "").strip()
    page_settings.letterhead_phone = request.POST.get("letterhead_phone", "").strip()
    page_settings.stamp_title = request.POST.get("stamp_title", "").strip()
    page_settings.stamp_location = request.POST.get("stamp_location", "").strip()
    page_settings.save()
    messages.success(request, "Alert Service, Verification Desk, and Letterhead settings saved!")


def _save_subscribers(request):
    new_email = request.POST.get("new_subscriber_email", "").strip().lower()
    if new_email:
        existing = NoticeSubscriber.objects.filter(email__iexact=new_email).first()
        if existing:
            if not existing.is_active:
                existing.is_active = True
                existing.save(update_fields=["is_active"])
        else:
            NoticeSubscriber.objects.create(email=new_email, is_active=True)

    active_ids = set(request.POST.getlist("sub_active"))
    delete_ids = set(request.POST.getlist("sub_delete"))
    if delete_ids:
        NoticeSubscriber.objects.filter(id__in=delete_ids).delete()

    for subscriber in NoticeSubscriber.objects.all():
        should_be_active = str(subscriber.id) in active_ids
        if subscriber.is_active != should_be_active:
            subscriber.is_active = should_be_active
            subscriber.save(update_fields=["is_active"])

    messages.success(request, "Alert subscribers updated!")


def _build_notices_context(request, notices_hero, page_settings, active_tab):
    notices_queryset = (
        Notice.objects.select_related("category")
        .prefetch_related("agendas")
        .order_by("-published_date", "-id")
    )
    subscribers_queryset = NoticeSubscriber.objects.all().order_by("-subscribed_at", "-id")
    notices_slides_count = HeroSlide.objects.filter(page="notices", is_active=True).count()

    categories_queryset = NoticeCategory.objects.all().order_by("name")
    if not categories_queryset.exists():
        for default_category in ["Corporate & AGM", "Financial Results", "Procurement & Tenders", "Public & Shareholder"]:
            if not NoticeCategory.objects.filter(name=default_category).exists():
                NoticeCategory.objects.create(name=default_category)
        categories_queryset = NoticeCategory.objects.all().order_by("name")

    all_categories = [category.name for category in categories_queryset]
    categories_data = [
        {
            "id": str(category.id),
            "name": category.name,
            "count": category.notices.count(),
        }
        for category in categories_queryset
    ]

    notices_data = [
        {
            "id": str(notice.id),
            "title": notice.title,
            "slug": notice.slug,
            "category": notice.category.name if notice.category else "",
            "category_id": str(notice.category_id) if notice.category_id else "",
            "published_date": notice.published_date.strftime("%Y-%m-%d") if notice.published_date else "",
            "published_display": (
                f"{notice.published_date.strftime('%B')} {notice.published_date.day}, {notice.published_date.year}"
                if notice.published_date else ""
            ),
            "reference_number": notice.reference_number,
            "status": notice.status,
            "urgent": notice.urgent,
            "summary": notice.summary,
            "meeting_time": notice.meeting_time,
            "venue": notice.venue,
            "book_closure_note": notice.book_closure_note,
            "signatory": notice.signatory,
            "officer": notice.officer,
            "document_url": notice.document.url if notice.document else "",
            "document_name": notice.document.name.split("/")[-1] if notice.document else "",
            "agendas": [
                {"id": str(agenda.id), "text": agenda.text, "deleted": False}
                for agenda in notice.agendas.all()
            ],
        }
        for notice in notices_queryset
    ]

    context = admin.site.each_context(request)
    context.update({
        "title": "Notice Management",
        "active_tab": active_tab,
        "notices_hero": notices_hero,
        "notices_slides_count": notices_slides_count,
        "page_settings": page_settings,
        "notices_list": notices_queryset,
        "total_notices": notices_queryset.count(),
        "active_notices": notices_queryset.filter(status="Active").count(),
        "archived_notices": notices_queryset.exclude(status="Active").count(),
        "subscribers": subscribers_queryset,
        "categories": categories_queryset,
        "categories_list": categories_data,
        "category_choices": all_categories,
        "status_choices": [choice[0] for choice in Notice.STATUS_CHOICES],
        "notices_json": json.dumps(notices_data),
        "categories_json": json.dumps(all_categories),
        "categories_full_json": json.dumps(categories_data),
    })
    return context
