from django.shortcuts import render, redirect
from django.contrib import admin, messages
from business.models import (
    BusinessOverview,
    BusinessPillar,
    BusinessArea,
)


def business_view(request):
    overview = BusinessOverview.objects.first()
    if not overview:
        overview = BusinessOverview.objects.create()
    active_tab = request.GET.get("tab", "overview")

    if request.method == "POST":
        action = request.POST.get("action")
        active_tab = request.POST.get("tab", "overview")

        if action == "save_overview":
            _save_business_overview(request, overview)
        elif action == "save_pillars_all":
            _save_business_pillars(request)
        elif action == "save_areas_all":
            _save_business_areas(request)

        return redirect(f"/dashboard/business/?tab={active_tab}")

    context = _build_business_context(request, overview, active_tab)
    return render(request, "admin/business_view.html", context)


def _save_business_overview(request, overview):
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


def _save_business_pillars(request):
    row_ids = request.POST.getlist("row_id")
    row_deletes = request.POST.getlist("row_delete")
    titles = request.POST.getlist("title")
    icons = request.POST.getlist("icon")
    descriptions = request.POST.getlist("description")

    for index in range(len(titles)):
        row_id = row_ids[index] if index < len(row_ids) else None
        is_deleted = row_deletes[index] == "1" if index < len(row_deletes) else False
        title = titles[index].strip()
        icon = icons[index] if index < len(icons) else "develop"
        description = descriptions[index].strip() if index < len(descriptions) else ""
        is_active = (request.POST.get(f"is_active_{row_id}") == "1") if row_id else (request.POST.get(f"is_active_new_{index}") == "1")

        if row_id:
            if is_deleted:
                BusinessPillar.objects.filter(id=row_id).delete()
            else:
                BusinessPillar.objects.filter(id=row_id).update(
                    title=title,
                    icon=icon,
                    description=description,
                    order=index + 1,
                    is_active=is_active,
                )
        elif title and not is_deleted:
            BusinessPillar.objects.create(
                title=title,
                icon=icon,
                description=description,
                order=index + 1,
                is_active=is_active,
            )

    messages.success(request, "Strategic pillars saved successfully!")


def _save_business_areas(request):
    row_ids = request.POST.getlist("row_id")
    row_deletes = request.POST.getlist("row_delete")
    titles = request.POST.getlist("title")
    icons = request.POST.getlist("icon")
    descriptions = request.POST.getlist("description")
    image_urls = request.POST.getlist("image_url")

    for index in range(len(titles)):
        row_id = row_ids[index] if index < len(row_ids) else None
        is_deleted = row_deletes[index] == "1" if index < len(row_deletes) else False
        title = titles[index].strip()
        icon = icons[index] if index < len(icons) else "hydropower"
        description = descriptions[index].strip() if index < len(descriptions) else ""
        image_url = image_urls[index].strip() if index < len(image_urls) else ""
        is_active = (request.POST.get(f"is_active_{row_id}") == "1") if row_id else (request.POST.get(f"is_active_new_{index}") == "1")
        uploaded_image = request.FILES.get(f"image_{row_id}") or request.FILES.get(f"image_new_{index}")

        if row_id:
            if is_deleted:
                BusinessArea.objects.filter(id=row_id).delete()
            else:
                area = BusinessArea.objects.filter(id=row_id).first()
                if area:
                    area.title = title
                    area.icon = icon
                    area.description = description
                    area.image_url = image_url
                    area.order = index + 1
                    area.is_active = is_active
                    if uploaded_image:
                        area.image = uploaded_image
                    elif request.POST.get(f"remove_image_{row_id}") == "1":
                        if area.image:
                            area.image.delete(save=False)
                        area.image = None
                    area.save()
        elif title and not is_deleted:
            area = BusinessArea.objects.create(
                title=title,
                icon=icon,
                description=description,
                image_url=image_url,
                order=index + 1,
                is_active=is_active,
            )
            if uploaded_image:
                area.image = uploaded_image
                area.save()

    messages.success(request, "Business areas saved successfully!")


def _build_business_context(request, overview, active_tab):
    context = admin.site.each_context(request)
    context.update({
        "title": "Business Operations & Strategy",
        "active_tab": active_tab,
        "overview": overview,
        "pillars": BusinessPillar.objects.all().order_by("order"),
        "areas": BusinessArea.objects.all().order_by("order"),
    })
    return context
