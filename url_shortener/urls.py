from django.contrib import admin
from django.urls import path, include
from django.contrib.auth.views import LoginView, LogoutView
from shortner.views import signup

urlpatterns = [
    path('admin/', admin.site.urls),
    path('login', LoginView.as_view(template_name='login.html'), name='login'),
    path('logout', LogoutView.as_view(), name='logout'),
    path('signup', signup, name='signup'),
    path('', include('shortner.urls')),
]
