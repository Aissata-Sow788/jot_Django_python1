from django.shortcuts import render

# Create your views here.

def liste_sites(request):
    sites = ['Dakar (Arena)', 'Saly (Beach Volley)', 'Diamniadio (Stade)']

    return render(request, 'sites.html', {'sites' : sites})
