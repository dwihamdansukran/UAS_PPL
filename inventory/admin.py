from django.contrib import admin
from .models import Kategori, Barang, Peminjaman


@admin.register(Kategori)
class KategoriAdmin(admin.ModelAdmin):
    list_display = ('nama_kategori', 'jumlah_barang', 'created_at')
    search_fields = ('nama_kategori',)


@admin.register(Barang)
class BarangAdmin(admin.ModelAdmin):
    list_display = ('nama_barang', 'kategori', 'jumlah', 'kondisi', 'status', 'created_at')
    list_filter = ('kategori', 'kondisi', 'status')
    search_fields = ('nama_barang',)


@admin.register(Peminjaman)
class PeminjamanAdmin(admin.ModelAdmin):
    list_display = ('nama_peminjam', 'nim', 'barang', 'tanggal_pinjam', 'tanggal_kembali', 'status', 'created_at')
    list_filter = ('status',)
    search_fields = ('nama_peminjam', 'nim')
