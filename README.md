# proyeksi-kebutuhan-rumah-layak

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Ekonomi%20%26%20UMKM-EC4899?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Proyeksi kebutuhan rumah layak 2025-2030 per daerah: proyeksi rumah tangga dan backlog, analisis keterjangkauan (price-to-income, simulasi KPR), gap subsidi, dan grafik.

![Preview proyeksi-kebutuhan-rumah-layak](assets/preview.png)

## Struktur Proyek

```
proyeksi-kebutuhan-rumah-layak/
├── .gitignore
├── requirements.txt
├── data/
│   ├── backlog_housing.csv
├── src/
│   ├── affordability_gap.py
│   ├── charts.py
│   ├── demand_projection.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/demand_projection.py
python src/affordability_gap.py
python src/charts.py
```

Grafik tersimpan di `proyeksi_rumah_layak.png`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
