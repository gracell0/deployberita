from rest_framework import permissions, viewsets
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters

from serializers import BeritaSerializer, KomentarSerializer
from .models import Berita, Komentar


class BeritaViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows berita to be viewed or edited.
    """
    queryset = Berita.objects.all().order_by("-tanggal")
    serializer_class = BeritaSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    search_fields = ['judul']


class KomentarViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows komentar to be viewed or edited.
    """
    queryset = Komentar.objects.all().order_by("-tanggal")
    serializer_class = KomentarSerializer

