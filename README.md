# NIM DFA Validator

## Implementasi DFA Untuk Validasi Dan Analisis Struktur Nomor Induk Mahasiswa TI Angkatan 24 Berbasis Web

---

## Deskripsi

NIM DFA Validator merupakan aplikasi berbasis website yang mengimplementasikan konsep **Deterministic Finite Automaton (DFA)** untuk melakukan validasi struktur Nomor Induk Mahasiswa (NIM) Fakultas Teknologi Informasi angkatan 2024.

Aplikasi akan membaca setiap digit NIM secara berurutan sesuai state DFA hingga mencapai state **Accept** atau **Reject**.

## Tautan Proyek (UAS)

- **Aplikasi Web Live (.my.id)**: [https://nama-domain-anda.my.id](https://nama-domain-anda.my.id) *(Ganti dengan tautan asli)*
- **Video Presentasi YouTube**: [https://youtube.com/watch?v=...](https://youtube.com/watch?v=...) *(Ganti dengan tautan asli)*

---

## Struktur NIM

| Bagian | Keterangan |
|---------|------------|
| 3012 | Kode Fakultas Teknologi Informasi |
| 400 | Kode Angkatan 2024 |
| 01-99 | Nomor Absen |

Contoh NIM valid

```
301240001
301240071
301240099
```

---

## Teknologi

- Python 3
- Flask
- HTML5
- CSS3
- Bootstrap 5
- JavaScript
- Font Awesome

---

## Struktur Project

```
nim-dfa-validator/

app.py
requirements.txt

dfa/
    analyzer.py
    validator.py
    state_machine.py

templates/
    base.html
    index.html
    result.html
    about.html
    error.html

static/

    css/
        style.css

    js/
        script.js
```

---

## Cara Menjalankan

### Clone Repository

```bash
git clone https://github.com/USERNAME/nim-dfa-validator.git
```

### Masuk Folder

```bash
cd nim-dfa-validator
```

### Install Library

```bash
pip install -r requirements.txt
```

### Jalankan

```bash
python app.py
```

Website akan berjalan pada

```
http://127.0.0.1:5000
```

---

## Contoh Pengujian

| Input | Hasil |
|--------|-------|
|301240071|Valid|
|301240099|Valid|
|301240001|Valid|
|301240000|Tidak Valid|
|401240071|Tidak Valid|
|301340071|Tidak Valid|

---

## DFA

State yang digunakan: `q0` s.d. `q9`, `Accept`, dan `Reject`.

### Diagram Transisi DFA

```mermaid
graph TD
    q0((q0)) -- "3" --> q1((q1))
    q1 -- "0" --> q2((q2))
    q2 -- "1" --> q3((q3))
    q3 -- "2" --> q4((q4))
    
    q4 -- "4" --> q5((q5))
    q5 -- "0" --> q6((q6))
    q6 -- "0" --> q7((q7))
    
    q7 -- "0-9 (Digit 1 Absen)" --> q8((q8))
    q8 -- "0-9 (Digit 2 Absen)" --> q9((q9))
    
    q9 -- "Cek 01-99" --> Accept(((Accept)))
    
    q0 -. "Selain 3" .-> Reject(((Reject)))
    q1 -. "Selain 0" .-> Reject
    q2 -. "Selain 1" .-> Reject
    q3 -. "Selain 2" .-> Reject
    q4 -. "Selain 4" .-> Reject
    q5 -. "Selain 0" .-> Reject
    q6 -. "Selain 0" .-> Reject
    q7 -. "Bukan Angka" .-> Reject
    q8 -. "Bukan Angka" .-> Reject
    q9 -. "Jika 00" .-> Reject
    
    classDef default fill:#f9f9f9,stroke:#333,stroke-width:2px;
    classDef accept fill:#d4edda,stroke:#28a745,stroke-width:3px;
    classDef reject fill:#f8d7da,stroke:#dc3545,stroke-width:3px;
    
    class Accept accept;
    class Reject reject;
```

---

## Author

Nama : (Isi Nama Mahasiswa)

NIM : (Isi NIM)

Program Studi : Teknik Informatika

Universitas Bale Bandung