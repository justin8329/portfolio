from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('portfolio_details/', views.portfolio_details, name='portfolio_details'),
    path('portfolio/', views.portfolio, name='portfolio'),
    path('resume/', views.resume, name='resume'),
    path('service_details/', views.service_details, name='service_details'),
    path('services/', views.services, name='services'),
    path('starter-page/', views.starter_page, name='starter_page'),
    # Add more paths here for amenities, gallery, etc., following the same pattern


]