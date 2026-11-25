from django.shortcuts import render, redirect
from django.contrib import admin, messages
from home.models import SiteSettings


def site_settings_view(request):
    settings_obj = SiteSettings.objects.first()
    if not settings_obj:
        settings_obj = SiteSettings.objects.create()

    if request.method == "POST":
        company_name = request.POST.get("company_name", "").strip()
        footer_tagline = request.POST.get("footer_tagline", "").strip()
        copyright_text = request.POST.get("copyright_text", "").strip()
        linkedin_url = request.POST.get("linkedin_url", "").strip()
        facebook_url = request.POST.get("facebook_url", "").strip()
        youtube_url = request.POST.get("youtube_url", "").strip()
        x_twitter_url = request.POST.get("x_twitter_url", "").strip()

        if company_name:
            settings_obj.company_name = company_name
        settings_obj.footer_tagline = footer_tagline
        settings_obj.copyright_text = copyright_text
        if "linkedin_url" in request.POST:
            settings_obj.linkedin_url = linkedin_url
        if "facebook_url" in request.POST:
            settings_obj.facebook_url = facebook_url
        if "youtube_url" in request.POST:
            settings_obj.youtube_url = youtube_url
        if "x_twitter_url" in request.POST:
            settings_obj.x_twitter_url = x_twitter_url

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
        **admin.site.each_context(request),
        "title": "Site Settings",
        "settings": settings_obj,
    }
    return render(request, "admin/site_settings.html", context)
