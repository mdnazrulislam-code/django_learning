from django.shortcuts import render
from django.http import HttpResponse


def hello(request, a,b):
    return HttpResponse(f'Hello World: {a} -> {b}')
 