from django.urls import path 
from .import views 

urlpatterns=[
    path('rhyme/<str:father>/<str:son>',views.rhyme),
    
]