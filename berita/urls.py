from django.urls import include, path
from berita.berita import views as berita_views

urlpatterns = [
    path('', include('berita.berita.urls')),
    path('daftarberita/', berita_views.daftar_berita, name='daftar_berita'),
    path('detail/<int:pk>/', berita_views.detail_berita, name='detail_berita'),
]
