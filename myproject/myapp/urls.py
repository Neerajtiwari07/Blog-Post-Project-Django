
from django.urls import path
from .import views
urlpatterns = [

    path('',views.home,name='home'),
path('about/',views.about,name='about'),
path('contact/',views.contact,name='contact'),
path('register/',views.register, name='register'),
path('login/', views.user_login, name='login'),
path('logout/', views.user_logout, name='logout'),
path('dashboard/', views.dashboard, name='dashboard'),

path('blog/<int:blog_id>/', views.blog_detail, name='blog_detail'),
path('createpost/', views.createpost, name='createpost'),
path('thank-you/',views.thank_you, name='thank_you'),
path('contact/', views.contact, name='contact'),
path('update-blog/<int:blog_id>/', views.update_blog, name='update_blog'),
    path('delete-blog/<int:blog_id>/', views.delete_blog, name='delete_blog'),
]