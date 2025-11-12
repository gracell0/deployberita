from rest_framework import serializers
from komentar.models import Berita, Komentar


class BeritaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Berita
        fields = ["id", "judul", "tanggal", "isi_berita", "gambar"]


class KomentarSerializer(serializers.ModelSerializer):
    class Meta:
        model = Komentar
        fields = ["nama", "tanggal", "isi_komentar", "berita"]
