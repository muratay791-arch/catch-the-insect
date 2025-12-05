# cargoproject/urls.py

from django.contrib import admin
from django.urls import path, include

# 1. Kendi View'larınızı doğru konumlardan import edin
from cargoposts.views import home 
from accounts.views import login_view, register_view
from django.contrib.auth.views import LogoutView # Django'nun hazır LogoutView'unu kullanmak en güvenlisi


urlpatterns = [
    path('admin/', admin.site.urls), 
    
    # --- KRİTİK ADIM: GİRİŞ/KAYIT/ÇIKIŞ URL'leri EN ÜSTE ALINDI ---
    path('login/', login_view, name='login'), # settings.py'deki LOGIN_URL burayı işaret eder
    path('register/', register_view, name='register'),
    path('logout/', LogoutView.as_view(), name='logout'), 
    
    # --- UYGULAMA URL'leri ---
    path('dashboard/', include('management.urls')),
    path('destek/', include('tickets.urls')),
    # Not: cargoposts'un kargo/ ve ana sayfada listeleme url'leri var.
    path('kargo/', include('cargoposts.urls')),
    
    # Ana Sayfa
    path('', home, name="home"),
    
    # UYARI: Daha önceki denemelerden kalma path('accounts/', include('django.contrib.auth.urls')), gibi satırlar SİLİNDİ.
]