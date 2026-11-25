import json
from django.shortcuts import render, redirect
from django.contrib import admin, messages

from investor.models import (
    InvestorDocument,
    InvestorStat,
    InvestorFAQ,
)
from about.models import AboutCompany
from home.models import SiteSettings


def investor_view(request):
    active_tab = request.GET.get("tab", "shareholding")
    company = AboutCompany.objects.first()
    if not company:
        company = AboutCompany.objects.create()

    site_settings = SiteSettings.objects.first()
    if not site_settings:
        site_settings = SiteSettings.objects.create()

    if request.method == "POST":
        action = request.POST.get("action")

        if action == "save_shareholding":
            _save_shareholding(request, company)
        elif action == "save_stats_all":
            _save_investor_stats(request)
        elif action == "save_documents_all":
            _save_investor_documents(request)
        elif action == "save_faqs_all":
            _save_investor_faqs(request)

        return redirect(f"/dashboard/investor/?tab={active_tab}")

    context = _build_investor_context(request, company, site_settings, active_tab)
    return render(request, "admin/investor_view.html", context)


def _save_shareholding(request, company):
    try:
        company.ownership_promoter_percent = int(request.POST.get("ownership_promoter_percent", company.ownership_promoter_percent))
        company.ownership_public_percent = int(request.POST.get("ownership_public_percent", company.ownership_public_percent))
    except (ValueError, TypeError):
        pass

    company.ownership_description = request.POST.get("ownership_description", company.ownership_description).strip()
    company.save()
    messages.success(request, "Shareholding structure & investor commitment saved successfully!")


def _save_investor_stats(request):
    row_ids = request.POST.getlist("row_id")
    row_deletes = request.POST.getlist("row_delete")
    labels = request.POST.getlist("label")
    values = request.POST.getlist("value")
    icons = request.POST.getlist("icon")
    is_actives = request.POST.getlist("is_active")

    total_rows = max(len(row_ids), len(labels))
    for index in range(total_rows):
        row_id = row_ids[index] if index < len(row_ids) else None
        is_deleted = (row_deletes[index] == "1") if index < len(row_deletes) else False
        label = labels[index].strip() if index < len(labels) else ""
        value = values[index].strip() if index < len(values) else ""
        icon = icons[index].strip() if index < len(icons) else "capital"
        is_active = (is_actives[index] == "1") if index < len(is_actives) else True

        if row_id:
            if is_deleted:
                InvestorStat.objects.filter(id=row_id).delete()
            else:
                InvestorStat.objects.filter(id=row_id).update(
                    label=label,
                    value=value,
                    icon=icon,
                    order=index + 1,
                    is_active=is_active,
                )
        elif label and not is_deleted:
            InvestorStat.objects.create(
                label=label,
                value=value,
                icon=icon,
                order=index + 1,
                is_active=is_active,
            )

    messages.success(request, "Key operational & investor metrics saved successfully!")


def _save_investor_documents(request):
    row_ids = request.POST.getlist("row_id")
    row_deletes = request.POST.getlist("row_delete")
    titles = request.POST.getlist("title")
    display_dates = request.POST.getlist("display_date")
    publish_dates = request.POST.getlist("published_date")
    external_urls = request.POST.getlist("external_url")
    is_actives = request.POST.getlist("is_active")

    total_rows = max(len(row_ids), len(titles))
    for index in range(total_rows):
        row_id = row_ids[index] if index < len(row_ids) else None
        is_deleted = (row_deletes[index] == "1") if index < len(row_deletes) else False
        title = titles[index].strip() if index < len(titles) else ""
        display_date = display_dates[index].strip() if index < len(display_dates) else ""
        published_date_str = publish_dates[index].strip() if index < len(publish_dates) else ""
        external_url = external_urls[index].strip() if index < len(external_urls) else ""
        is_active = (is_actives[index] == "1") if index < len(is_actives) else True

        file_upload = request.FILES.get(f"file_{row_id}") or request.FILES.get(f"file_new_{index}")
        remove_file = request.POST.get(f"remove_file_{row_id}") == "1"

        if row_id:
            if is_deleted:
                InvestorDocument.objects.filter(id=row_id).delete()
            else:
                doc = InvestorDocument.objects.filter(id=row_id).first()
                if doc:
                    doc.title = title
                    doc.display_date = display_date
                    doc.external_url = external_url
                    doc.order = index + 1
                    doc.is_active = is_active
                    if published_date_str:
                        doc.published_date = published_date_str
                    if file_upload:
                        doc.document = file_upload
                    elif remove_file:
                        if doc.document:
                            doc.document.delete(save=False)
                        doc.document = None
                    doc.save()
        elif title and not is_deleted:
            doc = InvestorDocument.objects.create(
                title=title,
                display_date=display_date,
                external_url=external_url,
                order=index + 1,
                is_active=is_active,
            )
            if published_date_str:
                doc.published_date = published_date_str
            if file_upload:
                doc.document = file_upload
            doc.save()

    messages.success(request, "Financial filings and investor documents saved successfully!")


def _save_investor_faqs(request):
    row_ids = request.POST.getlist("row_id")
    row_deletes = request.POST.getlist("row_delete")
    questions = request.POST.getlist("question")
    answers = request.POST.getlist("answer")
    is_actives = request.POST.getlist("is_active")

    total_rows = max(len(row_ids), len(questions))
    for index in range(total_rows):
        row_id = row_ids[index] if index < len(row_ids) else None
        is_deleted = (row_deletes[index] == "1") if index < len(row_deletes) else False
        question = questions[index].strip() if index < len(questions) else ""
        answer = answers[index].strip() if index < len(answers) else ""
        is_active = (is_actives[index] == "1") if index < len(is_actives) else True

        if row_id:
            if is_deleted:
                InvestorFAQ.objects.filter(id=row_id).delete()
            else:
                InvestorFAQ.objects.filter(id=row_id).update(
                    question=question,
                    answer=answer,
                    order=index + 1,
                    is_active=is_active,
                )
        elif question and not is_deleted:
            InvestorFAQ.objects.create(
                question=question,
                answer=answer,
                order=index + 1,
                is_active=is_active,
            )

    messages.success(request, "Investor FAQs saved successfully!")


def _build_investor_context(request, company, site_settings, active_tab):
    documents_queryset = InvestorDocument.objects.all().order_by("order", "-published_date")
    stats_queryset = InvestorStat.objects.all().order_by("order")
    faqs_queryset = InvestorFAQ.objects.all().order_by("order")

    stats_data = [
        {
            "id": str(item.id),
            "label": item.label,
            "value": item.value,
            "icon": item.icon,
            "is_active": item.is_active,
            "deleted": False,
        }
        for item in stats_queryset
    ]

    documents_data = [
        {
            "id": str(item.id),
            "title": item.title,
            "display_date": item.display_date,
            "published_date": item.published_date.strftime("%Y-%m-%d") if item.published_date else "",
            "document_url": item.document.url if item.document else "",
            "external_url": item.external_url,
            "has_document": bool(item.document),
            "is_active": item.is_active,
            "deleted": False,
        }
        for item in documents_queryset
    ]

    faqs_data = [
        {
            "id": str(item.id),
            "question": item.question,
            "answer": item.answer,
            "is_active": item.is_active,
            "deleted": False,
        }
        for item in faqs_queryset
    ]

    shareholding_data = {
        "promoter_percent": company.ownership_promoter_percent,
        "public_percent": company.ownership_public_percent,
        "description": company.ownership_description,
    }

    context = admin.site.each_context(request)
    context.update({
        "title": "Investor Relations Settings",
        "active_tab": active_tab,
        "company": company,
        "site_settings": site_settings,
        "documents": documents_queryset,
        "stats": stats_queryset,
        "faqs": faqs_queryset,
        "stat_icon_choices": InvestorStat.ICON_CHOICES,
        "stats_json": json.dumps(stats_data),
        "documents_json": json.dumps(documents_data),
        "faqs_json": json.dumps(faqs_data),
        "shareholding_json": json.dumps(shareholding_data),
    })
    return context
