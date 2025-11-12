# TODO List for Creating Berita and Komentar Models

- [x] Create Berita model in komentar/models.py with judul, tanggal, isi_berita, gambar fields
- [x] Create Komentar model in komentar/models.py with nama, tanggal, isi_komentar, berita (ForeignKey) fields
- [x] Create BeritaSerializer in serializers.py
- [x] Create KomentarSerializer in serializers.py
- [x] Create BeritaViewSet in komentar/views.py with search filtering
- [x] Create KomentarViewSet in komentar/views.py
- [x] Update berita/urls.py to include routers for berita and komentar
- [x] Run makemigrations and migrate
- [x] Test API endpoints
