from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def js(request):
    return HttpResponse('<h1><marquee>As i want to give dynamic functionality to my webpeg so i am using javascript<marquee/><h1/>')
