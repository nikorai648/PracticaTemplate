from django.shortcuts import render

def renderTemplate(request):
    data = {"nombre" : "Nicolas"}
    return render(request, 'templatesApp/FirstTemplate.html', data)
# Create your views here.
