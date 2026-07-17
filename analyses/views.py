from django.shortcuts import redirect, render
from django.contrib.auth.decorators import login_required
from .models import AnalysisProject

@login_required
def home(request):

    projects = AnalysisProject.objects.filter(
    owner=request.user
        ).order_by(
        "-created_at")

    context = {

        "projects": projects,

        "project_count": projects.count()

    }

    return render(
        request,
        "home.html",
        context
    )

@login_required
def create_project(request):

    if request.method == "POST":

        title = request.POST.get("title", "").strip()
        description = request.POST.get(
            "description",
            "",
        ).strip()

        if title:

            AnalysisProject.objects.create(
                owner=request.user,
                title=title,
                description=description,
            )

            return redirect("home")

    return render(
        request,
        "create_project.html",
    )
