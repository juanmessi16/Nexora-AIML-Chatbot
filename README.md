# Nexora AIML Chatbot

Chatbot sederhana berbasis **AIML** (*Artificial Intelligence Markup Language*) yang menggunakan **Flask** untuk antarmuka web serta menyediakan mode terminal.

## Struktur Proyek

- `app.py` — Server Flask untuk menjalankan web chatbot (`/` dan `/history.html`) serta endpoint API `/chat`.
- `chatbot.py` — Versi chatbot berbasis terminal (CLI).
- `brain.aiml` — Basis pengetahuan AIML (berisi 151 pola pertanyaan dan jawaban). Perubahan pada file ini otomatis dimuat ulang saat `app.py` berjalan.
- `template/` — Berisi `index.html` dan `history.html` untuk tampilan web.

## Cara Menjalankan

### 1. Web App (Flask)

Jalankan perintah berikut di terminal (PowerShell) dari folder proyek:

```powershell
.\.venv\Scripts\python.exe app.py
```

Atau aktifkan virtual environment terlebih dahulu:

```powershell
.\.venv\Scripts\Activate.ps1
python app.py
```

Setelah server berjalan, buka browser dan kunjungi:
`http://127.0.0.1:5000`

### 2. Mode Terminal (CLI)

```powershell
.\.venv\Scripts\python.exe chatbot.py
```

Ketik `exit` untuk keluar dari program.

## Daftar Contoh Pertanyaan

Berikut beberapa pertanyaan yang sudah dikenali oleh `brain.aiml`:

### Sapaan & Umum
- `Halo Nexora`
- `Siapa Anda`
- `Anda kenal Juan`
- `Kelas apa ini`
- `P`
- `Coba hitung 1 sampai 10`

### Teknologi & Pemrograman
- `Apa itu chatbot`
- `Apa itu komputer`
- `Apa itu internet`
- `Apa itu HTML`
- `Apa itu CSS`
- `Apa itu JavaScript`
- `Apa itu Python`
- `Apa itu database`
- `Apa itu algoritma`
- `Apa itu OOP`
- `Apa itu Git`
- `Apa itu GitHub`
- `Apa itu React`
- `Apa itu cyber security`

### Arsitektur & Desain
- `Apa itu konsep arsitektur`
- `Apa itu green building`
- `Apa itu interior`
- `Apa itu eksterior`
- `Apa itu BIM`
- `Apa itu AutoCAD`
- `Apa itu SketchUp`
- `Apa itu Revit`
- `Apa itu rendering`
- `Apa itu model 3D`
