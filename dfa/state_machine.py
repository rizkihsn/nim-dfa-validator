class StateMachine:
    """
    Mesin DFA untuk validasi NIM TI Angkatan 2024

    Format NIM:
    3012 | 400 | 01-99

    Contoh valid:
    301240001
    301240071
    301240099
    """

    def __init__(self):
        self.reset()

    def reset(self):
        self.current_state = "q0"
        self.path = ["q0"]
        self.error = ""

    def move(self, state):
        self.current_state = state
        self.path.append(state)

    def reject(self, message):
        self.move("Reject")
        self.error = message
        return False

    def validate(self, nim):

        self.reset()

        # Panjang harus 9 digit
        if len(nim) != 9:
            return self.reject("Panjang NIM harus 9 digit.")

        # Semua karakter harus berupa angka
        if not nim.isdigit():
            return self.reject("NIM hanya boleh berisi angka.")

        # q0 -> q1
        if nim[0] == "3":
            self.move("q1")
        else:
            return self.reject("Kode Fakultas tidak sesuai.")

        # q1 -> q2
        if nim[1] == "0":
            self.move("q2")
        else:
            return self.reject("Kode Fakultas tidak sesuai.")

        # q2 -> q3
        if nim[2] == "1":
            self.move("q3")
        else:
            return self.reject("Kode Fakultas tidak sesuai.")

        # q3 -> q4
        if nim[3] == "2":
            self.move("q4")
        else:
            return self.reject("Kode Fakultas tidak sesuai.")

        # q4 -> q5
        if nim[4] == "4":
            self.move("q5")
        else:
            return self.reject("Kode Angkatan tidak sesuai.")

        # q5 -> q6
        if nim[5] == "0":
            self.move("q6")
        else:
            return self.reject("Kode Angkatan tidak sesuai.")

        # q6 -> q7
        if nim[6] == "0":
            self.move("q7")
        else:
            return self.reject("Kode Angkatan tidak sesuai.")

        # q7 -> q8
        # Digit pertama nomor absen boleh 0-9
        if nim[7].isdigit():
            self.move("q8")
        else:
            return self.reject("Nomor absen tidak valid.")

        # q8 -> q9
        # Digit kedua nomor absen boleh 0-9
        if nim[8].isdigit():
            self.move("q9")
        else:
            return self.reject("Nomor absen tidak valid.")

        # Nomor absen harus 01-99 (00 tidak diperbolehkan)
        attendance = int(nim[7:9])

        if attendance < 1 or attendance > 99:
            return self.reject("Nomor absen harus 01 sampai 99.")

        # q9 -> Accept
        self.move("Accept")

        return True

    def get_path(self):
        return self.path

    def get_error(self):
        return self.error