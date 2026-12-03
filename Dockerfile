
# Menggunakan Python versi 3.12
FROM python:3.12-slim

# Menentukan folder kerja
WORKDIR /app

# Menyalin daftar library
COPY requirements.txt .

# Menginstal library
RUN pip install --no-cache-dir -r requirements.txt

# Menyalin seluruh kode aplikasi
COPY . .

# Membuka port aplikasi
EXPOSE 5000

# Menjalankan aplikasi
CMD ["python", "app.py"]
