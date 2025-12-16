from django.shortcuts import render, redirect
from .models import Project, ContactMessage
from .forms import ContactForm


def home(request):
    projects = Project.objects.all()
    return render(request, "home.html", {"projects": projects})


def contact(request):
    contact_form = ContactForm()
    success = False

    if request.method == 'POST':
        contact_form = ContactForm(request.POST)
        if contact_form.is_valid():
            cd = contact_form.cleaned_data
            ContactMessage.objects.create(
                name=cd['name'],
                email=cd['email'],
                message=cd['message']
            )
            success = True

    return render(request, "contact.html", {"contact_form": contact_form, "contact_success": success})
