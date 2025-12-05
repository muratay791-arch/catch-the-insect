# cargoposts/views.py
from django.shortcuts import render, redirect
from django.http import Http404
from django.contrib import messages
from datetime import datetime, timedelta

# --- PROTOTİP DUMMY KARGO VERİ SETİ ---
KARGOLAR = [
    {
        "takip_no": "FK123456789TR", "alici": "Ahmet Yılmaz", "adres": "İstanbul / Kadıköy",
        "durum": "TESLIM", "fiyat": 89.90, "olusturma": datetime.now() - timedelta(days=2),
        "guncelleme": datetime.now() - timedelta(hours=5),
        "gecmis": [{"tarih": datetime.now() - timedelta(days=2), "konum" : "Gönderi Kabul Edildi", "detay": "Kargo alındı"}]
    },
    {
        "takip_no": "FK987654321TR", "alici": "Ayşe Demir", "adres": "Ankara / Çankaya",
        "durum": "DAGITIMDA", "fiyat": 120.50, "olusturma": datetime.now() - timedelta(days=1),
        "guncelleme": datetime.now() - timedelta(hours=1), "gecmis": []
    },
]

# --- VIEW FONKSİYONLARI ---

def home(request):
    """ Ana sayfayı render eder ve Kargo Takip formunu işler. """
    if request.method == 'POST':
        takip_no = request.POST.get('takip_no')
        if takip_no:
            kargo_bulundu = next((k for k in KARGOLAR if k["takip_no"] == takip_no), None)
            if kargo_bulundu:
                return redirect('cargo_info', takip_no=takip_no)
            else:
                messages.error(request, f"Takip numarası ({takip_no}) bulunamadı.")
        else:
            messages.error(request, "Lütfen geçerli bir takip numarası girin.")
            
    return render(request, 'home.html')

def cargo_list(request):
    """ Kargo listesini Dummy veri ile gösterir. """
    # Filtreleme mantığı bu aşamada atlanmıştır, tüm KARGOLAR listelenir.
    return render(request, "cargo_list.html", {"kargolar": KARGOLAR})

def cargo_info(request, takip_no):
    """ Belirtilen takip numarasına ait kargo detayını gösterir. """
    detay = next((k for k in KARGOLAR if k["takip_no"] == takip_no), None)
    if not detay:
        raise Http404("Kargo bulunamadı.")
    return render(request, "cargo_info.html", {"kargo": detay})

def cargo_create(request):
    """ Yeni Kargo Oluşturma formunu gösterir (Veri kaydetme simülasyonu). """
    if request.method == 'POST':
        messages.success(request, "Yeni kargo başarıyla oluşturulmuştur. (Prototip)")
        return redirect('cargo_list') 
    return render(request, "cargo_create.html")