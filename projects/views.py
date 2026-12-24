from django.shortcuts import render, get_object_or_404
from .models import Project
from .forms import ProjectForm
from django.shortcuts import redirect

def project(request):
    #projects = Project.objects.all()
    #projects = Project.objects.filter(title="greenscholar")
    #projects = Project.objects.filter(title="hi")#display no projects availasble
    projects = Project.objects.order_by("title") #"-" for descending order and default for ascending order
    context = {
        "projects": projects,
    }

    return render(request, "projects/projects.html", context)

def project_detail(request, project_id):
    project = get_object_or_404(Project, pk=project_id)

    context = {
        "project": project,
    }

    return render(request, "projects/project_detail.html", context)

def project_create(request):
    form = ProjectForm()
    if request.method == "POST":
        form = ProjectForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("project")

    context = {
        "form": form,
    }

    return render(request, "projects/project_form.html", context)

def project_edit(request, project_id):
    project = get_object_or_404(Project, pk=project_id)
    form = ProjectForm(instance=project)
    if request.method == "POST":
        form = ProjectForm(request.POST, instance=project)
        if form.is_valid():
            form.save()
            return redirect("project_detail", project_id=project.id)
    context = {
        "project": project,
        "form": form,
        "is_edit": True,
    }
    return render(request, "projects/project_form.html", context)

def project_delete(request, project_id):
    project = get_object_or_404(Project, pk=project_id)

    if request.method == "POST":
        project.delete()
        return redirect("project")

    return render(
        request,
        "projects/project_confirm_delete.html",
        {"project": project},
    )
