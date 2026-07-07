from flask import Flask, request
from pypdf import PdfReader
import datetime
import requests
import urllib.parse # Modul baru untuk mengubah teks menjadi format URL aman

app = Flask(__name__)
indeks_halaman_sekarang = 0

# --- PINTU 1: ASISTEN AI GENERATIF (POLLINATIONS AI) ---
@app.route('/tanya')
def asisten_pencari():
    pertanyaan = request.args.get('q')
    if not pertanyaan:
        return "Saya tidak mendengar suara apa pun."
        
    pertanyaan_kecil = pertanyaan.lower()
    
    # 1. CEK JAM (Instan tanpa mikir)
    if "jam" in pertanyaan_kecil or "waktu" in pertanyaan_kecil:
        waktu_sekarang = datetime.datetime.now().strftime("%H:%M")
        return f"Saat ini menunjukkan pukul {waktu_sekarang}, Ruun."
        
    # 2. MENGGUNAKAN AI POLLINATIONS (Gratis & Pintar)
    try:
        # Prompt Engineering: Tetap eja 'Aruun' agar HP membacanya dengan benar
        instruksi = f"Kamu adalah asisten pintar dan teman ngobrol yang asik tapi tidak lebay. Namaku adalah Syahrun Maulana, pangil saya Aruun. Jawab pertanyaanku di bawah ini dengan bahasa Indonesia yang elegan dan santai. Jangan kaku seperti kamus. Jawab singkat maksimal 3 kalimat saja. Pertanyaan: {pertanyaan}"
        
        # Komputer butuh teks yang rapi (tidak ada spasi biasa) untuk dikirim lewat internet
        instruksi_aman = urllib.parse.quote(instruksi)
        url_ai = f"https://text.pollinations.ai/{instruksi_aman}"
        
        # Kurir laptop mengambil jawaban ke server AI Pollinations
        respons = requests.get(url_ai)
        
        # Jika sukses (kode 200)
        if respons.status_code == 200:
            return respons.text
        else:
            return "Waduh Ruun, server AI-nya lagi tidur. Coba bangunin lagi."
            
    except Exception as e:
        return f"Maaf Ruun, koneksi gagal lagi. Laporannya begini: {str(e)}"

# --- PINTU 2: Baca Buku ---
@app.route('/baca')
def mulai_baca_pdf():
    global indeks_halaman_sekarang
    try:
        reader = PdfReader(r"D:\coding\buku.pdf")
        for index, halaman in enumerate(reader.pages):
            teks = halaman.extract_text()
            if teks and teks.strip():
                indeks_halaman_sekarang = index
                return f"Membaca halaman {index + 1}.\n{teks}"
        return "Tidak ditemukan teks digital di dalam buku ini."
    except Exception as e:
        return f"Dapur error: {str(e)}"

# --- PINTU 3: Halaman Selanjutnya ---
@app.route('/selanjutnya')
def halaman_selanjutnya():
    global indeks_halaman_sekarang
    try:
        reader = PdfReader(r"D:\coding\buku.pdf")
        for index in range(indeks_halaman_sekarang + 1, len(reader.pages)):
            teks = reader.pages[index].extract_text()
            if teks and teks.strip():
                indeks_halaman_sekarang = index
                return f"Membaca halaman {index + 1}.\n{teks}"
        return "Buku sudah selesai."
    except Exception as e:
        return f"Dapur error: {str(e)}"

# --- PINTU 4: Halaman Sebelumnya ---
@app.route('/sebelumnya')
def halaman_sebelumnya():
    global indeks_halaman_sekarang
    try:
        reader = PdfReader(r"D:\coding\buku.pdf")
        for index in range(indeks_halaman_sekarang - 1, -1, -1):
            teks = reader.pages[index].extract_text()
            if teks and teks.strip():
                indeks_halaman_sekarang = index
                return f"Membaca halaman {index + 1}.\n{teks}"
        return "Ini adalah halaman pertama."
    except Exception as e:
        return f"Dapur error: {str(e)}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)