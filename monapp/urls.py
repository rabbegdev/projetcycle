from django.urls import path
from .views import inscription_user, login_user, logout_user, statistique
from . import views
from django.urls import path
from .views import DataveloListAPIView
urlpatterns = [

    path('inscription/', inscription_user, name='inscription_user'),
    path('login/', login_user, name='login'),
    path('logout/', logout_user, name='logout'),
    path('home/', statistique, name='statistique'),
    path('datavelo/', DataveloListAPIView.as_view(), name='datavelo'),
]
