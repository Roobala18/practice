from django.http import HttpResponse
from django.shortcuts import render


def demo(request):
    return HttpResponse("Hello, world.")


def index(request):
    return render(request, 'index.html')
