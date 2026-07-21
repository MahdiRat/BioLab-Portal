from pathlib import Path

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .models import AnalysisProject, Dataset


@login_required
def home(request):
    search_query = request.GET.get(
        "search",
        "",
    ).strip()

    projects = AnalysisProject.objects.filter(
        owner=request.user,
        )

    if search_query:

        projects = projects.filter(
            title__icontains=search_query,
        )

    projects = projects.order_by(
        "-created_at"
    )

    context = {
        "projects": projects,
        "project_count": projects.count(),
        "search_query": search_query,
    }

    return render(
        request,
        "home.html",
        context,
    )


@login_required
def create_project(request):
    if request.method == "POST":
        title = request.POST.get(
            "title",
            "",
        ).strip()

        description = request.POST.get(
            "description",
            "",
        ).strip()

        if not title:
            messages.error(
                request,
                "Project title is required.",
            )

            return render(
                request,
                "create_project.html",
                {
                    "title": title,
                    "description": description,
                },
            )

        AnalysisProject.objects.create(
            owner=request.user,
            title=title,
            description=description,
        )

        messages.success(
            request,
            "Project created successfully.",
        )

        return redirect("home")

    return render(
        request,
        "create_project.html",
    )


@login_required
def project_detail(request, project_id):
    project = get_object_or_404(
        AnalysisProject,
        id=project_id,
        owner=request.user,
    )

    datasets = project.datasets.all().order_by(
        "-uploaded_at"
    )

    context = {
        "project": project,
        "datasets": datasets,
    }

    return render(
        request,
        "project_detail.html",
        context,
    )


@login_required
def edit_project(request, project_id):
    project = get_object_or_404(
        AnalysisProject,
        id=project_id,
        owner=request.user,
    )

    if request.method == "POST":
        title = request.POST.get(
            "title",
            "",
        ).strip()

        description = request.POST.get(
            "description",
            "",
        ).strip()

        if not title:
            messages.error(
                request,
                "Project title is required.",
            )

            context = {
                "project": project,
            }

            return render(
                request,
                "edit_project.html",
                context,
            )

        project.title = title
        project.description = description
        project.save()

        messages.success(
            request,
            "Project updated successfully.",
        )

        return redirect(
            "project_detail",
            project.id,
        )

    context = {
        "project": project,
    }

    return render(
        request,
        "edit_project.html",
        context,
    )


@login_required
def delete_project(request, project_id):
    project = get_object_or_404(
        AnalysisProject,
        id=project_id,
        owner=request.user,
    )

    if request.method == "POST":
        project.delete()

        messages.success(
            request,
            "Project deleted successfully.",
        )

        return redirect("home")

    context = {
        "project": project,
    }

    return render(
        request,
        "delete_project.html",
        context,
    )


@login_required
def upload_dataset(request, project_id):
    project = get_object_or_404(
        AnalysisProject,
        id=project_id,
        owner=request.user,
    )

    if request.method == "POST":
        dataset_name = request.POST.get(
            "name",
            "",
        ).strip()

        uploaded_file = request.FILES.get("file")

        if not dataset_name:
            messages.error(
                request,
                "Dataset name is required.",
            )

            return redirect(
                "upload_dataset",
                project.id,
            )

        if not uploaded_file:
            messages.error(
                request,
                "Please select a file.",
            )

            return redirect(
                "upload_dataset",
                project.id,
            )

        extension = Path(
            uploaded_file.name
        ).suffix.lower().lstrip(".")

        allowed_file_types = {
            "csv": "CSV",
            "tsv": "TSV",
            "fasta": "FASTA",
            "fa": "FASTA",
            "fastq": "FASTQ",
            "fq": "FASTQ",
        }

        if extension not in allowed_file_types:
            messages.error(
                request,
                (
                    "Unsupported file type. "
                    "Please upload CSV, TSV, FASTA or FASTQ files."
                ),
            )

            return redirect(
                "upload_dataset",
                project.id,
            )

        Dataset.objects.create(
            project=project,
            name=dataset_name,
            file=uploaded_file,
            file_type=allowed_file_types[extension],
        )

        messages.success(
            request,
            "Dataset uploaded successfully.",
        )

        return redirect(
            "project_detail",
            project.id,
        )

    context = {
        "project": project,
    }

    return render(
        request,
        "upload_dataset.html",
        context,
    )


@login_required
def delete_dataset(request, dataset_id):
    dataset = get_object_or_404(
        Dataset,
        id=dataset_id,
        project__owner=request.user,
    )

    project_id = dataset.project.id

    if request.method == "POST":
        dataset.file.delete(
            save=False,
        )

        dataset.delete()

        messages.success(
            request,
            "Dataset deleted successfully.",
        )

        return redirect(
            "project_detail",
            project_id,
        )

    context = {
        "dataset": dataset,
    }

    return render(
        request,
        "delete_dataset.html",
        context,
    )