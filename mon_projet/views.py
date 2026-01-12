from django.shortcuts import render

def index(request):
    return render(request, "index.html")
def authentification(request):
    return render(request, "authentification.html")
def statistique(request):
    return render(request, "statistique.html")
def team(request):
    return render(request ,"team.html")


def login(request):
    return render(request,"login.html")


def stations(request):
    return render(request,"stations.html")
