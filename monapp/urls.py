from django.urls import path
from .views import inscription_user, login_user, logout_user, statistique

urlpatterns = [

    path('inscription/', inscription_user, name='inscription_user'),
    path('login/', login_user, name='login'),
    path('logout/', logout_user, name='logout'),
    path('home/', statistique, name='statistique'),
]


