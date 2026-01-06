from django.urls import path
from . import views

urlpatterns=[
    # path('Mahesh/',views.Mahesh),
    # path('Prabhas/',views.Prabhas),


    path('register/',views.register,name="register"),
    path('display/',views.display,name="display"),


    path('delete/<int:id>/',views.delete,name="delete"),
    path('edit/<int:id>/',views.edit,name="edit"),
    # path('first/',views.first),
    path('signin/',views.signin,name="signin"),
    path('signup/',views.signup,name="signup"),
    path('homepage/',views.homepage,name="home"),
    path('signout/',views.signout,name="signout"),
    path('series/',views.series,name="series"),
    path('display1/',views.display1,name="display1"),
]