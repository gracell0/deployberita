from django.shortcuts import render

def daftar_berita(request):
    return render(request, 'daftarberita.html')

def detail_berita(request, pk):
    return render(request, 'detail.html', {'pk': pk})
