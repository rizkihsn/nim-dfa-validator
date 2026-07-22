class NIMAnalyzer:
    """
    Menganalisis struktur NIM TI Angkatan 2024

    Format:
    3012 | 400 | 01-99
    """

    def __init__(self, nim):
        self.nim = nim

    def analyze(self):
        """
        Mengembalikan hasil analisis dalam bentuk dictionary
        """

        if len(self.nim) != 9 or not self.nim.isdigit():
            return None

        faculty_code = self.nim[:4]
        batch_code = self.nim[4:7]
        attendance = self.nim[7:]

        faculty_name = self.get_faculty_name(faculty_code)
        batch_name = self.get_batch_name(batch_code)

        return {
            "nim": self.nim,
            "faculty_code": faculty_code,
            "faculty_name": faculty_name,
            "batch_code": batch_code,
            "batch_name": batch_name,
            "attendance_number": attendance
        }

    def get_faculty_name(self, code):
        """
        Mengubah kode fakultas menjadi nama fakultas
        """

        mapping = {
            "3012": "Fakultas Teknologi Informasi"
        }

        return mapping.get(code, "Kode Fakultas Tidak Dikenal")

    def get_batch_name(self, code):
        """
        Mengubah kode angkatan menjadi nama angkatan
        """

        mapping = {
            "400": "Teknik Informatika Angkatan 2024"
        }

        return mapping.get(code, "Kode Angkatan Tidak Dikenal")