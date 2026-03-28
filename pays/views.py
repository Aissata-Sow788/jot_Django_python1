from django.shortcuts import render

# Create your views here.

def liste_pays(request):
    pays = ['Senagal', 'Mali', 'Gambie']

    return render(request, 'pays.html', {'pays': pays})