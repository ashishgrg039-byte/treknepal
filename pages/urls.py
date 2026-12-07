
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    # Trek pages
    path('treks/', views.trek_list, name='trek_list'),
    path('treks/<slug:slug>/', views.trek_detail, name='trek_detail'),

    # Blog pages
    path('blog/', views.blog_list, name='blog_list'),
    path('blog/<slug:slug>/', views.post_detail, name='post_detail'),

    # Login page
    path('login/', views.login_page, name='login'),
]
