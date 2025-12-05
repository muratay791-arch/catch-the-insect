from django.contrib import admin
from .models import Cargo, CargoHistory, Ticket # Yeni modelleri import ettik

# CargoHistory'yi Cargo modelinin içine gömmek için (Inline Yönetimi)
class CargoHistoryInline(admin.TabularInline):
    model = CargoHistory
    extra = 1 
    readonly_fields = ('tarih',)
    fields = ('konum', 'detay') 

@admin.register(Cargo)
class CargoAdmin(admin.ModelAdmin):
    # Kargo Yönetimi Listesi
    list_display = (
        'takip_no', 
        'alici', 
        'durum', 
        'fiyat', 
        'olusturma'
    )
    list_filter = ('durum',)
    search_fields = ('takip_no', 'alici')
    readonly_fields = ('olusturma', 'guncelleme')
    inlines = [CargoHistoryInline] # Geçmişi detay sayfasında göster

@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    # Ticket Yönetimi Listesi
    list_display = ('id', 'konu', 'email', 'durum', 'olusturma')
    list_filter = ('durum', 'konu')
    search_fields = ('email', 'mesaj')
    readonly_fields = ('olusturma', 'guncelleme')