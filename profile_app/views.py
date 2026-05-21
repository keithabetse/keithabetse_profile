from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import JsonResponse
from .models import Profile, ContactMessage
from .forms import ContactForm


def home(request):
    """Main profile page."""
    profile = Profile.objects.prefetch_related(
        'skills', 'experiences__points', 'education', 'projects'
    ).first()

    skills_by_category = {}
    if profile:
        for skill in profile.skills.all():
            cat = skill.get_category_display()
            skills_by_category.setdefault(cat, []).append(skill)

    context = {
        'profile': profile,
        'skills_by_category': skills_by_category,
        'contact_form': ContactForm(),
    }
    return render(request, 'profile_app/index.html', context)


def contact(request):
    """Handle contact form submission (AJAX-friendly)."""
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            ContactMessage.objects.create(**form.cleaned_data)
            if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                return JsonResponse({'success': True, 'message': 'Message sent successfully!'})
            messages.success(request, 'Your message has been sent!')
            return redirect('home')
        else:
            if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                return JsonResponse({'success': False, 'errors': form.errors})
    return redirect('home')
