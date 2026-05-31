from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Q
from django.core.management import call_command
from django.http import HttpResponse
from .models import Kategori, Barang, Peminjaman
from .forms import KategoriForm, BarangForm, PeminjamanPublicForm, PeminjamanAdminForm

def auto_migrate(request):
    try:
        call_command('makemigrations')
        call_command('migrate')
        return HttpResponse("Migrations applied successfully!")
    except Exception as e:
        return HttpResponse(f"Error: {e}")

def auto_seed(request):
    try:
        # Run migrations first
        call_command('makemigrations')
        call_command('migrate')
        
        # Create Superuser
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
            msg_su = "Superuser 'admin' created with password 'admin123'. "
        else:
            msg_su = "Superuser 'admin' already exists. "

        # Create Categories
        kategori_elektronik, _ = Kategori.objects.get_or_create(nama_kategori='Elektronik & Gadget')
        kategori_furnitur, _ = Kategori.objects.get_or_create(nama_kategori='Furnitur Kantor')
        kategori_atk, _ = Kategori.objects.get_or_create(nama_kategori='Alat Tulis Kantor (ATK)')

        # Create Items
        barang_data = [
            {'nama_barang': 'Laptop ASUS VivoBook 14', 'kategori': kategori_elektronik, 'jumlah': 2, 'kondisi': 'Baik', 'status': 'Tersedia'},
            {'nama_barang': 'Proyektor Epson EB-X400', 'kategori': kategori_elektronik, 'jumlah': 1, 'kondisi': 'Baik', 'status': 'Tersedia'},
            {'nama_barang': 'Meja Rapat Panjang Oval', 'kategori': kategori_furnitur, 'jumlah': 1, 'kondisi': 'Baik', 'status': 'Tersedia'},
            {'nama_barang': 'Kursi Kantor Direktur (Hidrolik)', 'kategori': kategori_furnitur, 'jumlah': 6, 'kondisi': 'Baik', 'status': 'Tersedia'},
            {'nama_barang': 'Papan Tulis Whiteboard 120x240', 'kategori': kategori_atk, 'jumlah': 2, 'kondisi': 'Baik', 'status': 'Tersedia'},
            {'nama_barang': 'Printer Brother DCP-T520W', 'kategori': kategori_elektronik, 'jumlah': 1, 'kondisi': 'Baik', 'status': 'Tersedia'},
            {'nama_barang': 'Lemari Arsip Besi 4 Pintu', 'kategori': kategori_furnitur, 'jumlah': 2, 'kondisi': 'Baik', 'status': 'Tersedia'},
            {'nama_barang': 'Kabel Roll 10 Meter', 'kategori': kategori_elektronik, 'jumlah': 3, 'kondisi': 'Baik', 'status': 'Tersedia'},
            {'nama_barang': 'Sound System Portable (Speaker Active)', 'kategori': kategori_elektronik, 'jumlah': 2, 'kondisi': 'Baik', 'status': 'Tersedia'},
            {'nama_barang': 'Kalkulator Citizen 12 Digit', 'kategori': kategori_atk, 'jumlah': 5, 'kondisi': 'Baik', 'status': 'Tersedia'},
        ]

        count_new = 0
        for item in barang_data:
            obj, created = Barang.objects.get_or_create(
                nama_barang=item['nama_barang'],
                defaults={
                    'kategori': item['kategori'],
                    'jumlah': item['jumlah'],
                    'kondisi': item['kondisi'],
                    'status': item['status'],
                }
            )
            if created:
                count_new += 1

        msg_inv = f"{count_new} barang baru ditambahkan ke inventaris."
        
        return HttpResponse(f"Seeding successful!<br><br>{msg_su}<br>{msg_inv}<br><br><a href='/'>Kembali ke Beranda</a> | <a href='/login/'>Login Admin</a>")
    except Exception as e:
        return HttpResponse(f"Error: {e}")

# ============================================================
# PUBLIC VIEWS
# ============================================================

def home(request):
    """Landing page dengan hero section dan statistik."""
    total_barang = Barang.objects.count()
    total_kategori = Kategori.objects.count()
    total_peminjaman = Peminjaman.objects.count()
    barang_tersedia = Barang.objects.filter(status='Tersedia').count()
    barang_list = Barang.objects.all()[:6]

    context = {
        'total_barang': total_barang,
        'total_kategori': total_kategori,
        'total_peminjaman': total_peminjaman,
        'barang_tersedia': barang_tersedia,
        'barang_list': barang_list,
    }
    return render(request, 'public/home.html', context)


def inventory_list(request):
    """Daftar inventaris dengan search dan filter kategori."""
    query = request.GET.get('q', '')
    kategori_id = request.GET.get('kategori', '')

    barang_list = Barang.objects.all()

    if query:
        barang_list = barang_list.filter(
            Q(nama_barang__icontains=query) |
            Q(kategori__nama_kategori__icontains=query)
        )

    if kategori_id:
        barang_list = barang_list.filter(kategori_id=kategori_id)

    kategori_list = Kategori.objects.all()

    context = {
        'barang_list': barang_list,
        'kategori_list': kategori_list,
        'query': query,
        'kategori_id': kategori_id,
    }
    return render(request, 'public/inventory.html', context)


def inventory_detail(request, pk):
    """Detail barang inventaris."""
    barang = get_object_or_404(Barang, pk=pk)
    peminjaman_list = Peminjaman.objects.filter(barang=barang).order_by('-created_at')[:5]

    context = {
        'barang': barang,
        'peminjaman_list': peminjaman_list,
    }
    return render(request, 'public/inventory_detail.html', context)


def borrow_item(request):
    """Form peminjaman barang (publik)."""
    if request.method == 'POST':
        form = PeminjamanPublicForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Permintaan peminjaman berhasil dikirim! Status: Pending.')
            return redirect('borrow_item')
        else:
            messages.error(request, 'Terjadi kesalahan. Silakan periksa kembali form Anda.')
    else:
        form = PeminjamanPublicForm()

    context = {'form': form}
    return render(request, 'public/borrow.html', context)


def about(request):
    """Halaman tentang BEM FMIPA USK."""
    return render(request, 'public/about.html')


# ============================================================
# AUTHENTICATION VIEWS
# ============================================================

def login_view(request):
    """Halaman login admin."""
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, f'Selamat datang, {user.username}!')
            return redirect('dashboard')
        else:
            messages.error(request, 'Username atau password salah.')

    return render(request, 'registration/login.html')


def logout_view(request):
    """Logout dan redirect ke home."""
    logout(request)
    messages.success(request, 'Anda telah berhasil logout.')
    return redirect('home')


# ============================================================
# DASHBOARD VIEWS
# ============================================================

@login_required
def dashboard(request):
    """Dashboard admin dengan statistik."""
    total_barang = Barang.objects.count()
    total_kategori = Kategori.objects.count()
    total_peminjaman = Peminjaman.objects.count()
    barang_dipinjam = Barang.objects.filter(status='Dipinjam').count()
    peminjaman_pending = Peminjaman.objects.filter(status='Pending').count()
    peminjaman_terbaru = Peminjaman.objects.all()[:5]

    context = {
        'total_barang': total_barang,
        'total_kategori': total_kategori,
        'total_peminjaman': total_peminjaman,
        'barang_dipinjam': barang_dipinjam,
        'peminjaman_pending': peminjaman_pending,
        'peminjaman_terbaru': peminjaman_terbaru,
    }
    return render(request, 'dashboard/dashboard.html', context)


# ============================================================
# KATEGORI CRUD
# ============================================================

@login_required
def kategori_list(request):
    """Daftar semua kategori."""
    kategori_list = Kategori.objects.all()
    context = {'kategori_list': kategori_list}
    return render(request, 'dashboard/kategori/list.html', context)


@login_required
def kategori_create(request):
    """Tambah kategori baru."""
    if request.method == 'POST':
        form = KategoriForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Kategori berhasil ditambahkan!')
            return redirect('kategori_list')
        else:
            messages.error(request, 'Terjadi kesalahan. Periksa kembali input Anda.')
    else:
        form = KategoriForm()

    context = {'form': form, 'title': 'Tambah Kategori'}
    return render(request, 'dashboard/kategori/form.html', context)


@login_required
def kategori_update(request, pk):
    """Edit kategori."""
    kategori = get_object_or_404(Kategori, pk=pk)
    if request.method == 'POST':
        form = KategoriForm(request.POST, instance=kategori)
        if form.is_valid():
            form.save()
            messages.success(request, 'Kategori berhasil diperbarui!')
            return redirect('kategori_list')
        else:
            messages.error(request, 'Terjadi kesalahan. Periksa kembali input Anda.')
    else:
        form = KategoriForm(instance=kategori)

    context = {'form': form, 'title': 'Edit Kategori', 'kategori': kategori}
    return render(request, 'dashboard/kategori/form.html', context)


@login_required
def kategori_delete(request, pk):
    """Hapus kategori."""
    kategori = get_object_or_404(Kategori, pk=pk)
    if request.method == 'POST':
        kategori.delete()
        messages.success(request, 'Kategori berhasil dihapus!')
        return redirect('kategori_list')

    context = {'kategori': kategori}
    return render(request, 'dashboard/kategori/delete.html', context)


# ============================================================
# BARANG CRUD
# ============================================================

@login_required
def barang_list(request):
    """Daftar semua barang."""
    barang_list = Barang.objects.select_related('kategori').all()
    context = {'barang_list': barang_list}
    return render(request, 'dashboard/barang/list.html', context)


@login_required
def barang_create(request):
    """Tambah barang baru."""
    if request.method == 'POST':
        form = BarangForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Barang berhasil ditambahkan!')
            return redirect('barang_list')
        else:
            messages.error(request, 'Terjadi kesalahan. Periksa kembali input Anda.')
    else:
        form = BarangForm()

    context = {'form': form, 'title': 'Tambah Barang'}
    return render(request, 'dashboard/barang/form.html', context)


@login_required
def barang_update(request, pk):
    """Edit barang."""
    barang = get_object_or_404(Barang, pk=pk)
    if request.method == 'POST':
        form = BarangForm(request.POST, request.FILES, instance=barang)
        if form.is_valid():
            form.save()
            messages.success(request, 'Barang berhasil diperbarui!')
            return redirect('barang_list')
        else:
            messages.error(request, 'Terjadi kesalahan. Periksa kembali input Anda.')
    else:
        form = BarangForm(instance=barang)

    context = {'form': form, 'title': 'Edit Barang', 'barang': barang}
    return render(request, 'dashboard/barang/form.html', context)


@login_required
def barang_delete(request, pk):
    """Hapus barang."""
    barang = get_object_or_404(Barang, pk=pk)
    if request.method == 'POST':
        barang.delete()
        messages.success(request, 'Barang berhasil dihapus!')
        return redirect('barang_list')

    context = {'barang': barang}
    return render(request, 'dashboard/barang/delete.html', context)


# ============================================================
# PEMINJAMAN CRUD
# ============================================================

@login_required
def peminjaman_list(request):
    """Daftar semua peminjaman."""
    peminjaman_list = Peminjaman.objects.select_related('barang').all()
    context = {'peminjaman_list': peminjaman_list}
    return render(request, 'dashboard/peminjaman/list.html', context)


@login_required
def peminjaman_create(request):
    """Tambah peminjaman baru (dari dashboard)."""
    if request.method == 'POST':
        form = PeminjamanAdminForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Peminjaman berhasil ditambahkan!')
            return redirect('peminjaman_list')
        else:
            messages.error(request, 'Terjadi kesalahan. Periksa kembali input Anda.')
    else:
        form = PeminjamanAdminForm()

    context = {'form': form, 'title': 'Tambah Peminjaman'}
    return render(request, 'dashboard/peminjaman/form.html', context)


@login_required
def peminjaman_update(request, pk):
    """Edit peminjaman."""
    peminjaman = get_object_or_404(Peminjaman, pk=pk)
    if request.method == 'POST':
        form = PeminjamanAdminForm(request.POST, instance=peminjaman)
        if form.is_valid():
            form.save()
            messages.success(request, 'Peminjaman berhasil diperbarui!')
            return redirect('peminjaman_list')
        else:
            messages.error(request, 'Terjadi kesalahan. Periksa kembali input Anda.')
    else:
        form = PeminjamanAdminForm(instance=peminjaman)

    context = {'form': form, 'title': 'Edit Peminjaman', 'peminjaman': peminjaman}
    return render(request, 'dashboard/peminjaman/form.html', context)


@login_required
def peminjaman_delete(request, pk):
    """Hapus peminjaman."""
    peminjaman = get_object_or_404(Peminjaman, pk=pk)
    if request.method == 'POST':
        peminjaman.delete()
        messages.success(request, 'Peminjaman berhasil dihapus!')
        return redirect('peminjaman_list')

    context = {'peminjaman': peminjaman}
    return render(request, 'dashboard/peminjaman/delete.html', context)


@login_required
def peminjaman_approve(request, pk):
    """Approve peminjaman dan update status barang."""
    peminjaman = get_object_or_404(Peminjaman, pk=pk)
    if request.method == 'POST':
        peminjaman.status = 'Approved'
        peminjaman.save()
        # Update status barang menjadi Dipinjam
        barang = peminjaman.barang
        barang.status = 'Dipinjam'
        barang.save()
        messages.success(request, f'Peminjaman oleh {peminjaman.nama_peminjam} telah disetujui!')
    return redirect('peminjaman_list')


@login_required
def peminjaman_reject(request, pk):
    """Reject peminjaman."""
    peminjaman = get_object_or_404(Peminjaman, pk=pk)
    if request.method == 'POST':
        peminjaman.status = 'Rejected'
        peminjaman.save()
        messages.success(request, f'Peminjaman oleh {peminjaman.nama_peminjam} telah ditolak.')
    return redirect('peminjaman_list')


@login_required
def peminjaman_return(request, pk):
    """Tandai peminjaman sebagai dikembalikan."""
    peminjaman = get_object_or_404(Peminjaman, pk=pk)
    if request.method == 'POST':
        peminjaman.status = 'Returned'
        peminjaman.save()
        # Update status barang menjadi Tersedia
        barang = peminjaman.barang
        barang.status = 'Tersedia'
        barang.save()
        messages.success(request, f'Barang {peminjaman.barang.nama_barang} telah dikembalikan!')
    return redirect('peminjaman_list')
