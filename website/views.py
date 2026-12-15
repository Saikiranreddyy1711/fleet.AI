from django.shortcuts import render

def home(request):
    return render(request, 'website/home.html')

def about(request):
    return render(request, 'website/about.html')

def features(request):
    return render(request, 'website/features.html')

def solutions(request):
    return render(request, 'website/solutions.html')

def ai_technology(request):
    return render(request, 'website/ai_technology.html')

def architecture(request):
    return render(request, 'website/architecture.html')


def contact(request):
    return render(request, 'website/contact.html')

def faq(request):
    return render(request, 'website/faq.html')

def privacy(request):
    return render(request, 'website/privacy.html')

def terms(request):
    return render(request, 'website/terms.html')
