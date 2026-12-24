from asyncio import base_futures
from django.http import HttpResponse
from django.shortcuts import render
from projects.models import Project

def home(request):
    context = {
        "page_title": "Home",
        "description": "Welcome to my developer portfolio",
    }
    return render(request, "core/home.html", context)

def about(request):
    context = {
        "page_title": "About Me",
        "description": "Welcome to my developer portfolio",
    }
    return render(request, "core/about.html", context)