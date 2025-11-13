# myfirstproject_new/main_app/views.py
from django.http import HttpResponse


def home(request):
    # Эта строка возвращает наш текст
    return HttpResponse("Привет, я ученик BrainLib")