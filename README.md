# Sistem Fuzzy Kecepatan Kipas Angin

Sistem logika fuzzy sederhana untuk menentukan kecepatan kipas angin
berdasarkan kondisi suhu dan kelembapan ruangan.

## Deskripsi

Program ini menggunakan metode logika fuzzy (Mamdani) untuk meniru
cara manusia memutuskan seberapa cepat kipas angin harus berputar.
Alih-alih logika ya/tidak yang kaku, sistem ini mempertimbangkan
kondisi lingkungan secara bertahap dan natural.

## Variabel

**Input:**
- Suhu ruangan (0–40 °C): Dingin, Sedang, Panas
- Kelembapan ruangan (0–100 %): Kering, Sedang, Lembap

**Output:**
- Kecepatan kipas (0–100): Lambat, Sedang, Cepat

## Aturan

| Kondisi | Hasil |
|---|---|
| Suhu Dingin & Kelembapan Kering | Kipas Lambat |
| Suhu Sedang & Kelembapan Sedang | Kipas Sedang |
| Suhu Panas & Kelembapan Lembap | Kipas Cepat |

## Cara Menjalankan

1. Install dependencies:
```
   pip install numpy scikit-fuzzy matplotlib
```

2. Jalankan program:
```
   python kipas_fuzzy.py
```

3. Ubah nilai input di baris ini sesuai kondisi yang ingin diuji:
```python
   sistem.input['suhu'] = 30        # dalam °C
   sistem.input['kelembapan'] = 70  # dalam %
```
