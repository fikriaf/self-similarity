# Visual Self-Similarity Simulation

Program Python untuk mensimulasikan dan memvisualisasikan self-similarity menggunakan berbagai metode.

## Program yang Tersedia

### 1. chaos_game_self_similarity.py
**Chaos Game** - Metode untuk menghasilkan fraktal self-similar seperti Sierpinski Triangle

### 2. visual_self_similarity.py  
**Signal Analysis** - Analisis self-similarity pada signal random

## Fitur

- Generate signal random dengan pola yang berulang
- Menghitung self-similarity matrix menggunakan jarak Euclidean
- Visualisasi multi-panel dengan berbagai colormap
- Analisis statistik dari similarity matrix
- Threshold visualization untuk highlight pola yang sangat mirip

## Instalasi

```bash
pip install -r requirements.txt
```

## Cara Menggunakan

```bash
python visual_self_similarity.py
```

Program akan menampilkan menu:
- **Mode 1 (Static)**: Visualisasi sekali jalan dengan data tetap
- **Mode 2 (Realtime)**: Animasi perubahan data secara realtime (default)

## Output

### Mode Static:
1. Visualisasi 4 panel yang menampilkan:
   - Signal random original
   - Self-similarity matrix (hot colormap)
   - Self-similarity matrix (viridis colormap)
   - High similarity regions (top 10%)
2. File gambar: `self_similarity_visualization.png`
3. Statistik similarity di console

### Mode Realtime:
1. Animasi 6 panel yang update secara realtime:
   - Signal random yang terus berubah
   - Self-similarity matrix (hot colormap) - update realtime
   - Self-similarity matrix (viridis colormap) - update realtime
   - Grafik statistik similarity over time
   - High similarity regions (top 10%) - update realtime
   - Frame counter dan mean similarity
2. Data baru ditambahkan setiap frame
3. Pola berulang diinjeksi secara periodik untuk menciptakan self-similarity

## Penjelasan

### Chaos Game (chaos_game_self_similarity.py)
Chaos Game adalah algoritma iteratif yang menghasilkan fraktal self-similar:
1. Mulai dari titik random
2. Pilih vertex random dari polygon
3. Lompat ke arah vertex dengan rasio tertentu (biasanya 0.5)
4. Ulangi ribuan kali

Hasilnya adalah pola fraktal yang menunjukkan self-similarity - setiap bagian kecil mirip dengan keseluruhan pola.

**Contoh fraktal yang dihasilkan:**
- **3 vertices, ratio 0.5**: Sierpinski Triangle
- **4 vertices, ratio 0.5**: Sierpinski Carpet  
- **5 vertices, ratio 0.5**: Pentagon Fractal

**Fitur:**
- Mode realtime dengan animasi pembentukan fraktal
- Zoom view untuk menunjukkan self-similarity
- Mode static untuk generate banyak points sekaligus
- Kustomisasi jumlah vertices dan jump ratio

### Signal Analysis (visual_self_similarity.py)
Self-similarity matrix menunjukkan seberapa mirip setiap bagian signal dengan bagian lainnya. Diagonal utama selalu memiliki similarity tertinggi (karena membandingkan titik dengan dirinya sendiri). Pola persegi atau garis di luar diagonal menunjukkan adanya pola yang berulang dalam signal.

## Cara Menjalankan

### Chaos Game:
```bash
python chaos_game_self_similarity.py
```

### Signal Analysis:
```bash
python visual_self_similarity.py
```
