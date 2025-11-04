from django.urls import path, re_path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('my-urls', views.dashboard, name='dashboard'),
    re_path(r'^(?P<short_code>[A-Za-z0-9]{6})/$', views.redirect_short_code, name='redirect_short_code'),
]
