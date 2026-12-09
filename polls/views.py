from django.http import HttpResponse


def index(request):
    return HttpResponse("Hello, SUTT this is Garv <3, you're at the polls index.")
