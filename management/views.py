from django.shortcuts import render
from django.contrib.auth.decorators import login_required
# Diğer arkadaşınızın uygulamasından modelleri import edin
from cargoposts.models import Cargo, Ticket

@login_required
def admin_dashboard(request):
    
    # İstatistik Kartları için veriler
    toplam_kargo = Cargo.objects.count()
    teslim_edilen = Cargo.objects.filter(durum='TESLIM').count()
    aktif_ticket = Ticket.objects.filter(durum='ACIK').count()
    
    # Yönetim Listeleri (Son 10 kayıt)
    son_kargolar = Cargo.objects.all().order_by('-olusturma')[:10]
    son_ticketler = Ticket.objects.all().order_by('-olusturma')[:10]
    
    context = {
        'toplam_kargo': toplam_kargo,
        'teslim_edilen': teslim_edilen,
        'aktif_ticket': aktif_ticket,
        'son_kargolar': son_kargolar,
        'son_ticketler': son_ticketler,
        'aktif_ticket_yuzde': (aktif_ticket / (Ticket.objects.count() or 1)) * 100, # Aktif ticket yüzdesi
    }
    
    # Bu view'un kullanılabilmesi için kullanıcının admin olması/giriş yapması gerekir
    return render(request, 'management/dashboard.html', context)