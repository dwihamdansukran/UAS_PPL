from django.db import models


class Kategori(models.Model):
    """Model untuk kategori barang inventaris."""
    nama_kategori = models.CharField(max_length=100, unique=True, verbose_name='Nama Kategori')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Dibuat Pada')

    class Meta:
        verbose_name = 'Kategori'
        verbose_name_plural = 'Kategori'
        ordering = ['nama_kategori']

    def __str__(self):
        return self.nama_kategori

    @property
    def jumlah_barang(self):
        return self.barang_set.count()


class Barang(models.Model):
    """Model untuk barang inventaris."""

    STATUS_CHOICES = [
        ('Tersedia', 'Tersedia'),
        ('Dipinjam', 'Dipinjam'),
        ('Rusak', 'Rusak'),
    ]

    KONDISI_CHOICES = [
        ('Baik', 'Baik'),
        ('Rusak Ringan', 'Rusak Ringan'),
        ('Rusak Berat', 'Rusak Berat'),
    ]

    nama_barang = models.CharField(max_length=200, verbose_name='Nama Barang')
    kategori = models.ForeignKey(
        Kategori,
        on_delete=models.CASCADE,
        verbose_name='Kategori'
    )
    jumlah = models.PositiveIntegerField(default=1, verbose_name='Jumlah')
    kondisi = models.CharField(
        max_length=20,
        choices=KONDISI_CHOICES,
        default='Baik',
        verbose_name='Kondisi'
    )
    foto = models.ImageField(
        upload_to='barang/',
        blank=True,
        null=True,
        verbose_name='Foto Barang'
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Tersedia',
        verbose_name='Status'
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Dibuat Pada')

    class Meta:
        verbose_name = 'Barang'
        verbose_name_plural = 'Barang'
        ordering = ['-created_at']

    def __str__(self):
        return self.nama_barang


class Peminjaman(models.Model):
    """Model untuk peminjaman barang."""

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
        ('Returned', 'Returned'),
    ]

    nama_peminjam = models.CharField(max_length=200, verbose_name='Nama Peminjam')
    nim = models.CharField(max_length=20, verbose_name='NIM')
    no_hp = models.CharField(max_length=15, verbose_name='Nomor HP')
    barang = models.ForeignKey(
        Barang,
        on_delete=models.CASCADE,
        verbose_name='Barang'
    )
    tanggal_pinjam = models.DateField(verbose_name='Tanggal Pinjam')
    tanggal_kembali = models.DateField(verbose_name='Tanggal Kembali')
    keperluan = models.TextField(verbose_name='Keperluan')
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending',
        verbose_name='Status'
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Dibuat Pada')

    class Meta:
        verbose_name = 'Peminjaman'
        verbose_name_plural = 'Peminjaman'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.nama_peminjam} - {self.barang.nama_barang}"
