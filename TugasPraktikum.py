class Buku:
    def __init__(self, judul, penulis, kode_buku, stok, lokasi_rak):
        self.judul = judul                  # public
        self.penulis = penulis              # public
        self.kode_buku = kode_buku          # public
        self._stok = stok                   # protected
        self.__lokasi_rak = lokasi_rak      # private

    # Getter & Setter lokasi rak (private)
    def get_lokasi_rak(self):
        return self.__lokasi_rak

    def set_lokasi_rak(self, lokasi_baru):
        if not lokasi_baru:
            raise ValueError("Lokasi rak tidak boleh kosong.")
        self.__lokasi_rak = lokasi_baru

    # Method tambah_stok & kurangi_stok
    def tambah_stok(self, jumlah=1):
        if jumlah < 1:
            raise ValueError("Jumlah penambahan stok harus minimal 1.")
        self._stok += jumlah

    def kurangi_stok(self, jumlah=1):
        if jumlah < 1:
            raise ValueError("Jumlah pengurangan stok harus minimal 1.")
        if self._stok < jumlah:
            raise ValueError(f"Stok buku '{self.judul}' tidak mencukupi.")
        self._stok -= jumlah

class Peminjaman:
    def __init__(self, kode_buku, tanggal_pinjam, tanggal_kembali="-", status="Dipinjam"):
        self.kode_buku = kode_buku
        self.tanggal_pinjam = tanggal_pinjam
        self.tanggal_kembali = tanggal_kembali
        self.status = status

    def info_peminjaman(self):
        return (
            f"Kode Buku: {self.kode_buku} | Tgl Pinjam: {self.tanggal_pinjam} | "
            f"Tgl Kembali: {self.tanggal_kembali} | Status: {self.status}"
        )

class Anggota:
    def __init__(self, id_anggota, nama, maks_pinjam=3, status_aktif=True):
        self.id_anggota = id_anggota        # public
        self.nama = nama                    # public
        self._maks_pinjam = maks_pinjam     # protected
        self.__status_aktif = status_aktif  # private
        self.daftar_peminjaman = []         # aggregation: Peminjaman

    # Getter & Setter status (private)
    def get_status(self):
        return self.__status_aktif

    def set_status(self, status_baru: bool):
        self.__status_aktif = bool(status_baru)

    # Method pinjam_buku() & kembalikan_buku()
    def pinjam_buku(self, buku: Buku, tanggal_pinjam: str):
        if not self.__status_aktif:
            print(f"Gagal: Anggota {self.nama} tidak aktif.")
            return

        sedang_dipinjam = [p for p in self.daftar_peminjaman if p.status == "Dipinjam"]
        if len(sedang_dipinjam) >= self._maks_pinjam:
            print(f"Gagal: {self.nama} sudah mencapai batas maksimal peminjaman ({self._maks_pinjam} buku).")
            return

        if buku._stok <= 0:
            print(f"Gagal: Stok buku '{buku.judul}' habis.")
            return

        buku.kurangi_stok(1)
        transaksi = Peminjaman(buku.kode_buku, tanggal_pinjam)  # association ke kode_buku
        self.daftar_peminjaman.append(transaksi)
        print(f"[Pinjam] {self.nama} berhasil meminjam '{buku.judul}' ({buku.kode_buku}).")

    def kembalikan_buku(self, buku: Buku, tanggal_kembali: str):
        for transaksi in self.daftar_peminjaman:
            if transaksi.kode_buku == buku.kode_buku and transaksi.status == "Dipinjam":
                transaksi.status = "Dikembalikan"
                transaksi.tanggal_kembali = tanggal_kembali
                buku.tambah_stok(1)
                print(f"[Kembali] {self.nama} mengembalikan '{buku.judul}' ({buku.kode_buku}).")
                return
        print(f"Gagal: Tidak ditemukan peminjaman aktif buku '{buku.judul}' oleh {self.nama}.")

# Relasi Composition: Perpustakaan <-> Buku
class Perpustakaan:
    def __init__(self, nama):
        self.nama = nama
        self.koleksi_buku = []

    def tambah_buku(self, judul, penulis, kode_buku, stok, lokasi_rak):
        buku = Buku(judul, penulis, kode_buku, stok, lokasi_rak)
        self.koleksi_buku.append(buku)
        return buku

if __name__ == "__main__":
    perpus = Perpustakaan("Perpustakaan STITEK Bontang")

    # d.1. Buat 3 buku 
    b1 = perpus.tambah_buku("Pemrograman Python", "Guido van Rossum", "BK001", 3, "Rak A1")
    b2 = perpus.tambah_buku("Struktur Data & Algoritma", "Rinaldi Munir", "BK002", 2, "Rak A2")
    b3 = perpus.tambah_buku("Basis Data", "Abdul Kadir", "BK003", 4, "Rak B1")

    # d.2. Buat 2 anggota
    a1 = Anggota("A001", "Budi", maks_pinjam=3, status_aktif=True)
    a2 = Anggota("A002", "Siti", maks_pinjam=2, status_aktif=True)

    print("=== Proses Peminjaman ===")
    # d.3. Anggota 1 pinjam 2 buku
    a1.pinjam_buku(b1, "2026-11-25")
    a1.pinjam_buku(b2, "2026-11-25")

    # d.4. Anggota 2 pinjam 1 buku
    a2.pinjam_buku(b3, "2026-11-25")

    print("\n=== Proses Pengembalian ===")
    # d.5. Pengembalian buku
    a1.kembalikan_buku(b1, "2026-11-28")

    # e.1. Informasi buku dan stoknya
    print("\n=== 1. Informasi Buku dan Stoknya ===")
    for b in perpus.koleksi_buku:
        print(
            f"[{b.kode_buku}] {b.judul} - {b.penulis} | "
            f"Stok: {b._stok} | Lokasi: {b.get_lokasi_rak()}"
        )

    # e.2. Informasi anggota
    print("\n=== 2. Informasi Anggota ===")
    for a in [a1, a2]:
        status_str = "Aktif" if a.get_status() else "Non-Aktif"
        print(
            f"[{a.id_anggota}] {a.nama} | Maks Pinjam: {a._maks_pinjam} | "
            f"Status: {status_str}"
        )

    # e.3. Daftar peminjaman masing-masing anggota
    print("\n=== 3. Daftar Peminjaman Masing-masing Anggota ===")
    for a in [a1, a2]:
        print(f"Anggota: {a.nama} ({a.id_anggota})")
        if not a.daftar_peminjaman:
            print("  - Belum ada riwayat peminjaman")
        else:
            for p in a.daftar_peminjaman:
                print(f"  - {p.info_peminjaman()}")


                