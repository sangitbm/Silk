import json
from django.shortcuts import render, redirect
from django.contrib import admin, messages
from sustainability.models import (
    SustainabilityInitiative,
    SustainabilityGalleryItem,
    SustainabilityHero,
)


def sustainability_view(request):
    active_tab = request.GET.get("tab", "initiatives")
    hero = SustainabilityHero.objects.first()
    if not hero:
        hero = SustainabilityHero.objects.create()

    if request.method == "POST":
        action = request.POST.get("action")

        if action == "save_hero":
            _save_sustainability_hero(request, hero)
        elif action == "save_initiatives_all":
            _save_initiatives(request)
        elif action == "save_gallery_all":
            _save_gallery(request)

        return redirect(f"/dashboard/sustainability/?tab={active_tab}")

    context = _build_sustainability_context(request, hero, active_tab)
    return render(request, "admin/sustainability_view.html", context)


def _save_sustainability_hero(request, hero):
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


def _save_initiatives(request):
    row_ids = request.POST.getlist("row_id")
    row_deletes = request.POST.getlist("row_delete")
    titles = request.POST.getlist("title")
    descriptions = request.POST.getlist("description")
    icons = request.POST.getlist("icon")
    is_actives = request.POST.getlist("is_active")

    total_rows = max(len(row_ids), len(titles))
    for index in range(total_rows):
        row_id = row_ids[index] if index < len(row_ids) else None
        is_deleted = row_deletes[index] == "1" if index < len(row_deletes) else False
        title = titles[index].strip() if index < len(titles) else ""
        description = descriptions[index].strip() if index < len(descriptions) else ""
        icon = icons[index].strip() if index < len(icons) else "environment"
        is_active = is_actives[index] == "1" if index < len(is_actives) else True

        if row_id:
            if is_deleted:
                SustainabilityInitiative.objects.filter(id=row_id).delete()
            else:
                SustainabilityInitiative.objects.filter(id=row_id).update(
                    title=title,
                    description=description,
                    icon=icon,
                    order=index + 1,
                    is_active=is_active,
                )
        elif title and not is_deleted:
            SustainabilityInitiative.objects.create(
                title=title,
                description=description,
                icon=icon,
                order=index + 1,
                is_active=is_active,
            )

    messages.success(request, "Sustainability initiatives saved successfully!")


def _save_gallery(request):
    row_ids = request.POST.getlist("row_id")
    row_deletes = request.POST.getlist("row_delete")
    titles = request.POST.getlist("title")
    subtitles = request.POST.getlist("subtitle")
    alt_texts = request.POST.getlist("alt_text")
    image_urls = request.POST.getlist("image_url")
    is_actives = request.POST.getlist("is_active")

    total_rows = max(len(row_ids), len(titles))
    for index in range(total_rows):
        row_id = row_ids[index] if index < len(row_ids) else None
        is_deleted = row_deletes[index] == "1" if index < len(row_deletes) else False
        title = titles[index].strip() if index < len(titles) else ""
        subtitle = subtitles[index].strip() if index < len(subtitles) else ""
        alt_text = alt_texts[index].strip() if index < len(alt_texts) else ""
        image_url = image_urls[index].strip() if index < len(image_urls) else ""
        is_active = is_actives[index] == "1" if index < len(is_actives) else True
        image_file = request.FILES.get(f"image_{row_id}") or request.FILES.get(f"image_new_{index}")

        if row_id:
            if is_deleted:
                SustainabilityGalleryItem.objects.filter(id=row_id).delete()
            else:
                gallery_item = SustainabilityGalleryItem.objects.filter(id=row_id).first()
                if gallery_item:
                    gallery_item.title = title
                    gallery_item.subtitle = subtitle
                    gallery_item.alt_text = alt_text
                    gallery_item.image_url = image_url
                    gallery_item.order = index + 1
                    gallery_item.is_active = is_active
                    if image_file:
                        gallery_item.image = image_file
                    elif request.POST.get(f"remove_image_{row_id}") == "1":
                        if gallery_item.image:
                            gallery_item.image.delete(save=False)
                        gallery_item.image = None
                    gallery_item.save()
        elif (title or image_url or image_file) and not is_deleted:
            gallery_item = SustainabilityGalleryItem.objects.create(
                title=title or "Gallery Item",
                subtitle=subtitle,
                alt_text=alt_text,
                image_url=image_url,
                order=index + 1,
                is_active=is_active,
            )
            if image_file:
                gallery_item.image = image_file
                gallery_item.save()

    messages.success(request, "Sustainability photo impact gallery saved successfully!")


def _build_sustainability_context(request, hero, active_tab):
    initiatives_queryset = SustainabilityInitiative.objects.all().order_by("order")
    gallery_queryset = SustainabilityGalleryItem.objects.all().order_by("order")

    initiatives_data = [
        {
            "id": str(item.id),
            "title": item.title,
            "description": item.description,
            "icon": item.icon,
            "is_active": item.is_active,
            "deleted": False,
        }
        for item in initiatives_queryset
    ]
    gallery_data = [
        {
            "id": str(item.id),
            "title": item.title,
            "subtitle": item.subtitle,
            "alt_text": item.alt_text,
            "image_url": item.image_url,
            "preview_url": item.image.url if item.image else item.image_url,
            "has_image_file": bool(item.image),
            "is_active": item.is_active,
            "deleted": False,
        }
        for item in gallery_queryset
    ]
    hero_data = {
        "title": hero.title,
        "subtitle": hero.subtitle,
        "tagline": hero.tagline,
        "side_tagline": hero.side_tagline,
        "quote_text": hero.quote_text,
        "bgUrl": hero.background_image_url,
        "currentFileUrl": hero.background_image.url if hero.background_image else "",
    }

    context = admin.site.each_context(request)
    context.update({
        "title": "Sustainability Settings",
        "active_tab": active_tab,
        "hero": hero,
        "initiatives": initiatives_queryset,
        "gallery": gallery_queryset,
        "icon_choices": SustainabilityInitiative.ICON_CHOICES,
        "initiatives_json": json.dumps(initiatives_data),
        "gallery_json": json.dumps(gallery_data),
        "hero_json": json.dumps(hero_data),
    })
    return context
