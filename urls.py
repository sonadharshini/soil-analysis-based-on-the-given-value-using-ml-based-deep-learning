from django.urls import path
from .views import home,index, profile, RegisterView,logout_view
from . import views

urlpatterns = [
    path('', home, name='users-home'),
    path('register/', RegisterView.as_view(), name='users-register'),
    path('profile/', profile, name='users-profile'),
    path('logout_view/',logout_view,name='logout_view'),
    path('index/', index, name='users-index'),

    path('Metrics_report/',views.Metrics_report,name='Metrics_report'),
    path('Deploy_8/',views.Deploy_8,name='Deploy_8'),

    path('Crop',views.Crop,name='Crop'),

    path('Deploy_10/', views.Deploy_10, name='Deploy_10'),
    path('weather_db/',views.weather_db,name='weather_db'),
    path('profile_list/',views.profile_list,name='profile_list'),
    path('map/', views.map_page, name='map_page'),





    
    
    ]


 