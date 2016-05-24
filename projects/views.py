from django.shortcuts import render, get_object_or_404
from .models import *
from pages.models import Page

def projects_index(request):
    pages = Page.objects.exclude(slug='')
    projects = Project.objects.all()
    return render(request, 'projects/index.html', {
        'current_url': 'projects',
        'pages': pages,
        'projects': projects,
    })

def project(request, slug):
    project = get_object_or_404(Project, slug=slug)
    pages = Page.objects.exclude(slug='')
    return render(request, 'projects/project.html', {
        'current_url': 'projects',
        'pages': pages,
        'project': project,
    })
