from django.shortcuts import render, redirect
from django.contrib import admin, messages
from home.models import HeroSlide, PageHeroHeader
from about.models import AboutCompany


PAGE_TABS = [
    ("home", "Home Page"),
    ("about", "About Us"),
    ("business", "Our Business"),
    ("projects", "Our Projects"),
    ("sustainability", "Sustainability"),
    ("investor", "Investor Relations"),
    ("notices", "Notices"),
    ("media", "Media & Press"),
    ("contact", "Contact Us"),
]


def hero_slides_view(request):
    current_page = request.GET.get("page", "home")
    valid_pages = [page[0] for page in PAGE_TABS]
    if current_page not in valid_pages:
        current_page = "home"

    if request.method == "POST":
        action = request.POST.get("action", "")

        if action == "add_slide":
            target_page = _add_hero_slide(request, current_page)
            return redirect(f"/dashboard/hero-slides/?page={target_page}")
        elif action == "save_slides":
            target_page = _save_hero_slides(request, current_page)
            return redirect(f"/dashboard/hero-slides/?page={target_page}")
        elif action == "save_header":
            target_page = _save_hero_header(request, current_page)
            return redirect(f"/dashboard/hero-slides/?page={target_page}")

    context = _build_hero_slides_context(request, current_page)
    return render(request, "admin/hero_slides_view.html", context)


def _add_hero_slide(request, current_page):
    target_page = request.POST.get("target_page", current_page)
    title = request.POST.get("new_title", "").strip()
    subtitle = request.POST.get("new_subtitle", "").strip()
    image_url = request.POST.get("new_image_url", "").strip()
    uploaded_image = request.FILES.get("new_image")

    current_count = HeroSlide.objects.filter(page=target_page).count()
    slide = HeroSlide.objects.create(
        page=target_page,
        title=title,
        subtitle=subtitle,
        image_url=image_url,
        order=current_count + 1,
        is_active=True,
    )
    if uploaded_image:
        slide.image = uploaded_image
        slide.save()

    messages.success(request, f"New slide added to {dict(PAGE_TABS).get(target_page, target_page)}.")
    return target_page


def _save_hero_slides(request, current_page):
    target_page = request.POST.get("target_page", current_page)
    slide_ids = request.POST.getlist("slide_id")
    delete_flags = request.POST.getlist("slide_delete")
    titles = request.POST.getlist("slide_title")
    subtitles = request.POST.getlist("slide_subtitle")
    image_urls = request.POST.getlist("slide_image_url")
    orders = request.POST.getlist("slide_order")
    actives = request.POST.getlist("slide_active")

    for index, slide_id in enumerate(slide_ids):
        if not slide_id:
            continue
        try:
            slide = HeroSlide.objects.get(id=slide_id)
        except HeroSlide.DoesNotExist:
            continue

        if index < len(delete_flags) and delete_flags[index] == "1":
            slide.delete()
            continue

        slide.title = titles[index].strip() if index < len(titles) else ""
        slide.subtitle = subtitles[index].strip() if index < len(subtitles) else ""
        slide.image_url = image_urls[index].strip() if index < len(image_urls) else ""
        try:
            slide.order = int(orders[index]) if index < len(orders) else index + 1
        except ValueError:
            slide.order = index + 1

        slide.is_active = (slide_id in actives) or (index < len(actives) and actives[index] == "1")

        file_key = f"slide_file_{slide_id}"
        if request.FILES.get(file_key):
            slide.image = request.FILES[file_key]

        slide.save()

    messages.success(request, f"Hero slides for {dict(PAGE_TABS).get(target_page, target_page)} saved successfully.")
    return target_page


def _save_hero_header(request, current_page):
    target_page = request.POST.get("target_page", current_page)
    header = PageHeroHeader.objects.filter(page=target_page).first()
    if not header:
        header = PageHeroHeader.objects.create(page=target_page)
    header.title = request.POST.get("title", "").strip()
    header.subtitle = request.POST.get("subtitle", "").strip()
    header.tagline_left = request.POST.get("tagline_left", "").strip()
    header.tagline_right = request.POST.get("tagline_right", "").strip()
    header.side_tagline = request.POST.get("side_tagline", "").strip()
    header.extra_note = request.POST.get("extra_note", "").strip()
    header.save()

    if target_page == "about":
        company = AboutCompany.objects.first()
        if not company:
            company = AboutCompany.objects.create()
        if header.subtitle:
            company.hero_subtitle = header.subtitle
        if header.tagline_left:
            company.hero_tagline_left = header.tagline_left
        if header.tagline_right:
            company.hero_tagline_right = header.tagline_right
        company.save()

    messages.success(request, f"Hero text headings for {dict(PAGE_TABS).get(target_page, target_page)} updated successfully.")
    return target_page


def _build_hero_slides_context(request, current_page):
    slides_queryset = HeroSlide.objects.filter(page=current_page).order_by("order", "id")
    page_counts = {
        page[0]: HeroSlide.objects.filter(page=page[0], is_active=True).count()
        for page in PAGE_TABS
    }

    tabs_with_meta = [
        {
            "id": page[0],
            "name": page[1],
            "count": page_counts[page[0]],
            "is_active": page[0] == current_page,
        }
        for page in PAGE_TABS
    ]

    header_object = PageHeroHeader.objects.filter(page=current_page).first()
    if not header_object:
        header_object = PageHeroHeader.objects.create(page=current_page)

    context = {
        **admin.site.each_context(request),
        "title": "Hero Banners & Slide Manager",
        "current_page": current_page,
        "current_page_name": dict(PAGE_TABS).get(current_page, current_page),
        "tabs": tabs_with_meta,
        "slides": slides_queryset,
        "hero_header": header_object,
        "total_active_slides": HeroSlide.objects.filter(is_active=True).count(),
    }
    return context
