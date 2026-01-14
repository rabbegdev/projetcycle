"""from django.shortcuts import render, redirect
from django.contrib.auth.models import User  # modèle User de Django
from django.contrib import messages  # pour afficher les erreurs/messages
def inscription_user(request):
    if request.method == 'POST':
        username = request.POST.get('nom')
        firstname = request.POST.get('prenom')
        email = request.POST.get('email')
        password = request.POST.get('password')
        username = f"{nom}_{prenom}".lower()

        # Vérifier si le username existe déjà
        if User.objects.filter(username=username).exists():
            messages.error(request, "Ce nom d'utilisateur existe déjà !")
            return redirect('inscription_user')

        # Créer l'utilisateur
        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()

        messages.success(request, "Utilisateur créé avec succès !")
        return redirect('login')  # ou vers une page de connexion

    return render(request, 'authentification.html')  # ton template"""
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required 

def inscription_user(request):
    if request.method == 'POST':
        nom = request.POST.get('nom')
        prenom = request.POST.get('prenom')
        email = request.POST.get('email')
        password = request.POST.get('password')

        # Créer un username unique à partir de nom + prenom
        username = f"{nom}_{prenom}".lower()

        # Vérifier si le username existe déjà
        if User.objects.filter(username=username).exists():
            messages.error(request, "Ce nom d'utilisateur existe déjà !")
            return redirect('inscription_user')

        # Créer l'utilisateur
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=prenom,
            last_name=nom
        )
        user.save()

        messages.success(request, "Utilisateur créé avec succès !")
        return redirect('login')  # redirige vers la page de login

    return render(request, 'authentification.html')  # ton template

"""def login_user(request):
    # Pour l'instant, on renvoie simplement vers une page de connexion
    # (Vous devrez créer un fichier login.html plus tard)
    return render(request, 'login.html')"""
"""def login_user(request):
    if request.method == 'POST':
        username = request.POST.get('email')
        password = request.POST.get('password')

        user = authenticate(request, email=email, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, f"Bienvenue {username} !")
            return redirect('home')  # ou autre page après login
        else:
            messages.error(request, "Nom d'utilisateur ou mot de passe incorrect")

    return render(request, 'login.html')"""
def login_user(request):
    if request.method == 'POST':
        username = request.POST.get('email')  # doit correspondre au name dans le formulaire
        password = request.POST.get('password')
        
        try:
            user_obj = User.objects.get(username=username)
            username = user_obj.username
        except User.DoesNotExist:
            messages.error(request, "Email ou mot de passe incorrect")
            return redirect('login')
        user = authenticate(request, username=username, password=password)  # authenticate avec username

        if user is not None:
            login(request, user)
            messages.success(request, f"Bienvenue {username} !")
            return redirect('statistique')  # page protégée après login
        else:
            messages.error(request, "Nom d'utilisateur ou mot de passe incorrect")

    return render(request, 'login.html')

# Vue pour la page d'accueil protégée
@login_required(login_url='login')  # redirige vers login si pas connecté
def statistique(request):
    return render(request, 'statistique.html')

def logout_user(request):
    logout(request)
    messages.success(request, "Vous êtes déconnecté.")
    return redirect('login')

# Create your views here.
