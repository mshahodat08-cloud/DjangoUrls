from django.http import HttpResponse
from .models import Kitob, Talaba, Kurs


def kitoblar(request):
    kitoblar = Kitob.objects.all()
    text = ""

    for k in kitoblar:
        text += f"{k.nom} - {k.muallif} <br>"

    return HttpResponse(text)


def talabalar(request):
    talabalar = Talaba.objects.all()
    text = ""

    for t in talabalar:
        text += f"{t.ism} - {t.yosh} yosh <br>"

    return HttpResponse(text)


def kurslar(request):
    kurslar = Kurs.objects.all()
    text = ""

    for k in kurslar:
        text += f"{k.nom} - {k.davomiylik} oy <br>"

    return HttpResponse(text)
