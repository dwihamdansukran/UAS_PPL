from django import forms
from .models import Kategori, Barang, Peminjaman


class KategoriForm(forms.ModelForm):
    """Form untuk CRUD Kategori."""

    class Meta:
        model = Kategori
        fields = ['nama_kategori']
        widgets = {
            'nama_kategori': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Masukkan nama kategori...',
                'id': 'id_nama_kategori',
            }),
        }


class BarangForm(forms.ModelForm):
    """Form untuk CRUD Barang."""

    class Meta:
        model = Barang
        fields = ['nama_barang', 'kategori', 'jumlah', 'kondisi', 'foto', 'status']
        widgets = {
            'nama_barang': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Masukkan nama barang...',
                'id': 'id_nama_barang',
            }),
            'kategori': forms.Select(attrs={
                'class': 'form-select',
                'id': 'id_kategori',
            }),
            'jumlah': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '0',
                'id': 'id_jumlah',
            }),
            'kondisi': forms.Select(attrs={
                'class': 'form-select',
                'id': 'id_kondisi',
            }),
            'foto': forms.ClearableFileInput(attrs={
                'class': 'form-control',
                'id': 'id_foto',
                'accept': 'image/*',
            }),
            'status': forms.Select(attrs={
                'class': 'form-select',
                'id': 'id_status',
            }),
        }


class PeminjamanPublicForm(forms.ModelForm):
    """Form peminjaman untuk halaman publik (tanpa field status)."""

    class Meta:
        model = Peminjaman
        fields = ['nama_peminjam', 'nim', 'no_hp', 'barang', 'tanggal_pinjam', 'tanggal_kembali', 'keperluan']
        widgets = {
            'nama_peminjam': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nama lengkap peminjam...',
                'id': 'id_nama_peminjam',
            }),
            'nim': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nomor Induk Mahasiswa...',
                'id': 'id_nim',
            }),
            'no_hp': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '08xxxxxxxxxx',
                'id': 'id_no_hp',
            }),
            'barang': forms.Select(attrs={
                'class': 'form-select',
                'id': 'id_barang',
            }),
            'tanggal_pinjam': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date',
                'id': 'id_tanggal_pinjam',
            }),
            'tanggal_kembali': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date',
                'id': 'id_tanggal_kembali',
            }),
            'keperluan': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Jelaskan keperluan peminjaman...',
                'id': 'id_keperluan',
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Hanya tampilkan barang yang tersedia
        self.fields['barang'].queryset = Barang.objects.filter(status='Tersedia')


class PeminjamanAdminForm(forms.ModelForm):
    """Form peminjaman untuk dashboard admin (dengan field status)."""

    class Meta:
        model = Peminjaman
        fields = ['nama_peminjam', 'nim', 'no_hp', 'barang', 'tanggal_pinjam', 'tanggal_kembali', 'keperluan', 'status']
        widgets = {
            'nama_peminjam': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nama lengkap peminjam...',
            }),
            'nim': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nomor Induk Mahasiswa...',
            }),
            'no_hp': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '08xxxxxxxxxx',
            }),
            'barang': forms.Select(attrs={
                'class': 'form-select',
            }),
            'tanggal_pinjam': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date',
            }),
            'tanggal_kembali': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date',
            }),
            'keperluan': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Jelaskan keperluan peminjaman...',
            }),
            'status': forms.Select(attrs={
                'class': 'form-select',
            }),
        }
