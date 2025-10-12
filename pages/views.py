from django.shortcuts import render

# Create your views here.

from django.views.generic import TemplateView


class MainPage(TemplateView):
    template_name = 'pages/home.html'

class AboutPage(TemplateView):
    template_name = 'pages/about.html'

