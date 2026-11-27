class Mahasiswa:
    def __init__(self, nim, nama, semester, ipk):
        self.nim = nim              # public
        self.nama = nama            # public
        self._semester = semester   # protected
        self.__ipk = ipk            # private

    def get_semester(self):
        return self._semester

    def set_semester(self, semester_baru):
        if semester_baru < 1:
            raise ValueError("Semester tidak boleh kurang dari 1.")
        self._semester = semester_baru

    def get_ipk(self):
        return self.__ipk

    def set_ipk(self, ipk_baru):
        if not (0.0 <= ipk_baru <= 4.0):
            raise ValueError("IPK harus antara 0.0 dan 4.0.")
        self.__ipk = round(ipk_baru, 2)

    def status_ipk(self):
        if self.__ipk >= 3.5:
            return "Cum Laude"
        elif self.__ipk >= 2.5:
            return "Good"
        return "Remedial"

    def info(self):
        return (
            f"NIM: {self.nim} | Nama: {self.nama} | "
            f"Semester: {self._semester} | IPK: {self.__ipk} ({self.status_ipk()})"
        )

if __name__ == "__main__":
    m1 = Mahasiswa("23001", "Budi", 3, 3.45)
    m2 = Mahasiswa("23002", "Siti", 5, 3.80)

    print("=== Data Awal ===")
    print(m1.info())
    print(m2.info())

    m1.set_semester(4)
    m1.set_ipk(3.60)
    m2.set_semester(6)
    m2.set_ipk(3.92)

    print("\n=== Data Setelah Diubah ===")
    print(m1.info())
    print(m2.info())

    