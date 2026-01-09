from django.urls import path
from django.contrib.auth.views import LogoutView
from . import views

app_name = "blog"

urlpatterns = [
    path('', views.home, name = "homepage"),
    path('post/<str:slug>/', views.detail, name = "detail"),
    path('contact', views.contactView, name = "contact"),
    path('sign-up', views.signUp, name = "signup"),
    path('create', views.create_post, name='create_form'),
    path('logout/', LogoutView.as_view(next_page='blog:homepage'), name='logout'),
    path('me/', views.user_description, name='user_description'),
    path("user/<str:username>/", views.user_profile_view, name="user_profile"),
    path('post/<slug:slug>/edit/', views.edit_post, name='edit_post'),
    path('delete/<slug:slug>/', views.delete_post, name='delete_post'),
    path('search/', views.search_posts, name='search_results'),
    path('edit', views.edit_post, name = 'edit_post')
]
