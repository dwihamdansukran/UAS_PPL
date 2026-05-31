from django.urls import path
from . import views

urlpatterns = [
    # ---- Setup URLs ----
    path('migrate/', views.auto_migrate, name='auto_migrate'),
    path('seed/', views.auto_seed, name='auto_seed'),

    # ---- Public URLs ----
    path('', views.home, name='home'),
    path('inventaris/', views.inventory_list, name='inventory_list'),
    path('inventaris/<int:pk>/', views.inventory_detail, name='inventory_detail'),
    path('peminjaman/', views.borrow_item, name='borrow_item'),
    path('tentang/', views.about, name='about'),

    # ---- Auth URLs ----
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # ---- Dashboard ----
    path('dashboard/', views.dashboard, name='dashboard'),

    # ---- Kategori CRUD ----
    path('dashboard/kategori/', views.kategori_list, name='kategori_list'),
    path('dashboard/kategori/tambah/', views.kategori_create, name='kategori_create'),
    path('dashboard/kategori/edit/<int:pk>/', views.kategori_update, name='kategori_update'),
    path('dashboard/kategori/hapus/<int:pk>/', views.kategori_delete, name='kategori_delete'),

    # ---- Barang CRUD ----
    path('dashboard/barang/', views.barang_list, name='barang_list'),
    path('dashboard/barang/tambah/', views.barang_create, name='barang_create'),
    path('dashboard/barang/edit/<int:pk>/', views.barang_update, name='barang_update'),
    path('dashboard/barang/hapus/<int:pk>/', views.barang_delete, name='barang_delete'),

    # ---- Peminjaman CRUD ----
    path('dashboard/peminjaman/', views.peminjaman_list, name='peminjaman_list'),
    path('dashboard/peminjaman/tambah/', views.peminjaman_create, name='peminjaman_create'),
    path('dashboard/peminjaman/edit/<int:pk>/', views.peminjaman_update, name='peminjaman_update'),
    path('dashboard/peminjaman/hapus/<int:pk>/', views.peminjaman_delete, name='peminjaman_delete'),
    path('dashboard/peminjaman/approve/<int:pk>/', views.peminjaman_approve, name='peminjaman_approve'),
    path('dashboard/peminjaman/reject/<int:pk>/', views.peminjaman_reject, name='peminjaman_reject'),
    path('dashboard/peminjaman/return/<int:pk>/', views.peminjaman_return, name='peminjaman_return'),
]
