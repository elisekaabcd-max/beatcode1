from django.shortcuts import render

# Create your views here.

from django.views.generic import TemplateView


class MainPage(TemplateView):
    template_name = 'pages/buy.html'

class AboutPage(TemplateView):
    template_name = 'pages/sell.html'

class InfoPage(TemplateView):
    template_name = 'pages/info_page.html'

