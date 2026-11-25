from django.shortcuts import render, redirect
from django.contrib import admin, messages
from projects.models import (
    Project,
    ProjectSpecification,
    ProjectGalleryImage,
    ProjectHero,
    ProjectFlowStep,
)


def projects_view(request):
    hero = ProjectHero.objects.first()
    if not hero:
        hero = ProjectHero.objects.create()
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
        form_project_id = request.POST.get("project_id", project.id)
        current_project = Project.objects.filter(pk=form_project_id).first() or project

        if action == "save_hero":
            _save_project_hero(request, hero)
            return redirect(f"/dashboard/projects/?project_id={current_project.id}&tab=hero")
        elif action == "save_details":
            _save_project_details(request, current_project)
        elif action == "save_specs_all":
            _save_project_specs(request, current_project)
        elif action == "save_flow_steps":
            _save_project_flow_steps(request, current_project)
        elif action == "save_gallery_all":
            _save_project_gallery(request, current_project)

        return redirect(f"/dashboard/projects/?project_id={current_project.id}&tab={active_tab}")

    context = _build_projects_context(request, hero, project, active_tab)
    return render(request, "admin/projects_view.html", context)


def _save_project_hero(request, hero):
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


def _save_project_details(request, current_project):
    current_project.name = request.POST.get("name", current_project.name).strip()
    slug_value = request.POST.get("slug", "").strip()
    if slug_value:
        current_project.slug = slug_value
    current_project.status = request.POST.get("status", current_project.status)
    current_project.capacity = request.POST.get("capacity", current_project.capacity).strip()
    current_project.location = request.POST.get("location", current_project.location).strip()
    current_project.description = request.POST.get("description", "").strip()
    current_project.image_caption = request.POST.get("image_caption", "").strip()
    current_project.featured_image_url = request.POST.get("featured_image_url", "").strip()
    current_project.is_active = request.POST.get("is_active") == "1"

    if request.FILES.get("featured_image"):
        current_project.featured_image = request.FILES["featured_image"]
    elif request.POST.get("remove_image") == "1":
        if current_project.featured_image:
            current_project.featured_image.delete(save=False)
        current_project.featured_image = None

    current_project.save()
    messages.success(request, f"{current_project.name} details updated successfully!")


def _save_project_specs(request, current_project):
    row_ids = request.POST.getlist("row_id")
    row_deletes = request.POST.getlist("row_delete")
    parameters = request.POST.getlist("parameter")
    details_list = request.POST.getlist("details")
    columns = request.POST.getlist("column")

    for index in range(len(parameters)):
        row_id = row_ids[index] if index < len(row_ids) else None
        is_deleted = row_deletes[index] == "1" if index < len(row_deletes) else False
        parameter = parameters[index].strip()
        details = details_list[index].strip() if index < len(details_list) else ""
        column = columns[index] if index < len(columns) else "left"

        if row_id:
            if is_deleted:
                ProjectSpecification.objects.filter(id=row_id, project=current_project).delete()
            else:
                ProjectSpecification.objects.filter(id=row_id, project=current_project).update(
                    parameter=parameter,
                    details=details,
                    column=column,
                    order=index + 1,
                )
        elif parameter and not is_deleted:
            ProjectSpecification.objects.create(
                project=current_project,
                parameter=parameter,
                details=details,
                column=column,
                order=index + 1,
            )

    _save_project_flow_steps(request, current_project)
    messages.success(request, f"Technical specifications and flow steps for {current_project.name} saved successfully!")


def _save_project_flow_steps(request, current_project):
    step_ids = request.POST.getlist("step_id")
    titles = request.POST.getlist("step_title")
    lines_one = request.POST.getlist("line_one")
    lines_two = request.POST.getlist("line_two")

    if not titles:
        return

    for index in range(len(titles)):
        step_id = step_ids[index] if index < len(step_ids) else None
        title = titles[index].strip()
        line_one = lines_one[index].strip() if index < len(lines_one) else ""
        line_two = lines_two[index].strip() if index < len(lines_two) else ""

        if step_id:
            ProjectFlowStep.objects.filter(id=step_id, project=current_project).update(
                title=title,
                line_one=line_one,
                line_two=line_two,
                order=index + 1,
            )
        elif title:
            ProjectFlowStep.objects.create(
                project=current_project,
                step_number=index + 1,
                title=title,
                line_one=line_one,
                line_two=line_two,
                order=index + 1,
            )


def _save_project_gallery(request, current_project):
    row_ids = request.POST.getlist("row_id")
    row_deletes = request.POST.getlist("row_delete")
    captions = request.POST.getlist("caption")
    image_urls = request.POST.getlist("image_url")

    for index in range(len(captions)):
        row_id = row_ids[index] if index < len(row_ids) else None
        is_deleted = row_deletes[index] == "1" if index < len(row_deletes) else False
        caption = captions[index].strip()
        image_url = image_urls[index].strip() if index < len(image_urls) else ""
        uploaded_image = request.FILES.get(f"image_{row_id}") or request.FILES.get(f"image_new_{index}")

        if row_id:
            if is_deleted:
                ProjectGalleryImage.objects.filter(id=row_id, project=current_project).delete()
            else:
                image_item = ProjectGalleryImage.objects.filter(id=row_id, project=current_project).first()
                if image_item:
                    image_item.caption = caption
                    image_item.image_url = image_url
                    image_item.order = index + 1
                    if uploaded_image:
                        image_item.image = uploaded_image
                    elif request.POST.get(f"remove_image_{row_id}") == "1":
                        if image_item.image:
                            image_item.image.delete(save=False)
                        image_item.image = None
                    image_item.save()
        elif (caption or image_url or uploaded_image) and not is_deleted:
            image_item = ProjectGalleryImage.objects.create(
                project=current_project,
                caption=caption,
                image_url=image_url,
                order=index + 1,
            )
            if uploaded_image:
                image_item.image = uploaded_image
                image_item.save()

    messages.success(request, f"Gallery images for {current_project.name} saved successfully!")


def _build_projects_context(request, hero, project, active_tab):
    context = admin.site.each_context(request)
    context["title"] = "Projects Portfolio"
    context["active_tab"] = active_tab
    context["hero"] = hero
    context["all_projects"] = Project.objects.all().order_by("order", "name")
    context["project"] = project
    context["specs_left"] = project.specifications.filter(column="left").order_by("order")
    context["specs_right"] = project.specifications.filter(column="right").order_by("order")
    context["all_specs"] = project.specifications.all().order_by("column", "order")

    flow_steps = project.flow_steps.all().order_by("order", "step_number")
    if not flow_steps.exists():
        default_steps = [
            (1, "1. Intake", "Water is diverted", "from Luja Khola"),
            (2, "2. Headrace & Penstock", "Water is carried through", "underground/tunnelled penstock to the powerhouse"),
            (3, "3. Powerhouse", "Water drives turbines", "to generate electricity"),
            (4, "4. Transmission Line", "Electricity is transmitted", "via 132kV line (35 km)"),
            (5, "5. National Grid", "Clean energy", "for a stronger Nepal"),
        ]
        for number, title, line_one, line_two in default_steps:
            ProjectFlowStep.objects.create(
                project=project,
                step_number=number,
                title=title,
                line_one=line_one,
                line_two=line_two,
                order=number,
            )
        flow_steps = project.flow_steps.all().order_by("order", "step_number")

    context["flow_steps"] = flow_steps
    context["gallery"] = project.gallery.all().order_by("order")
    return context
