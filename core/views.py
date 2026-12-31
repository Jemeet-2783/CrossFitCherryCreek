from django.shortcuts import render

from programs.models import Program
from schedules.models import ClassInfo
from trainers.models import Trainer


def home(request):
    programs = Program.objects.filter(is_approved=True)[:3]
    return render(request, 'core/home.html', {'programs': programs})


def about(request):
    return render(request, 'core/about.html')


def programs(request):
    items = Program.objects.filter(is_approved=True)
    return render(request, 'core/programs.html', {'programs': items})


def classes(request):
    items = ClassInfo.objects.filter(program__is_approved=True).select_related('program')
    return render(request, 'core/classes.html', {'classes': items})


def trainers(request):
    items = Trainer.objects.filter(is_approved=True)
    return render(request, 'core/trainers.html', {'trainers': items})


def contact(request):
    return render(request, 'core/contact.html')
