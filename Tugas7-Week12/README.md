## Informasi Alamat & Sumber Dataset Kaggle
* **Tautan Sumber Dataset Asli**: Dokumen ini menggunakan repositori data terstruktur resmi dari platform Kaggle: [Kaggle - Pokemon with stats Dataset](https://www.kaggle.com/datasets/abcsds/pokemon)
* **Nama Berkas Sumber**: `pokemon.csv`

---

## Penjelasan Singkat Isi Dataset
Dataset ini merupakan kumpulan data sekunder yang merangkum seluruh karakteristik status statistik (*base stats*) dari berbagai generasi gim Pokémon (Generasi 1 hingga Generasi 6). Isi dari dataset ini merepresentasikan metrik kekuatan, pembagian elemen kasta, serta tingkat kelangkaan makhluk hidup di dalam ekosistem dunia Pokémon. 

Melalui data ini, aplikasi dashboard dirancang untuk memetakan populasi Pokémon, melakukan komparasi kekuatan tempur antar elemen (`Type 1`), melihat sebaran makhluk legendaris (`Legendary`), serta menganalisis tren perkembangan jumlah spesies yang dirilis oleh pengembang pada setiap generasi (`Generation`). Analisis ini sangat berguna untuk memahami keseimbangan mekanik (*game balancing*) di dalam struktur permainan Pokémon.

---

### Penjelasan Makna Kolom Utama Dataset
Aplikasi menguraikan dan memetakan struktur file CSV ke dalam antarmuka visual berdasarkan indikator parameter kolom berikut:

| Nama Kolom | Jenis Tipe Data | Penjelasan Makna Data |
| :--- | :--- | :--- |
| `index_name` | INTEGER | ID indeks urutan entri unik dari setiap spesies Pokémon. |
| `Name` | TEXT | Nama resmi dari spesies Pokémon (contoh: Bulbasaur, Charmander). |
| `Type 1` | TEXT | Kategori elemen/tipe utama bawaan Pokémon (digunakan sebagai basis Filter Utama Dashboard). |
| `Type 2` | TEXT | Elemen sekunder/tambahan pendukung (bisa bernilai kosong jika bertipe tunggal). |
| `HP` | INTEGER | *Hit Points*, kapasitas nyawa dasar untuk mengukur daya tahan menahan serangan musuh. |
| `Attack` | INTEGER | Tingkat kekuatan daya serang fisik dasar (*Physical Attack*). |
| `Defense` | INTEGER | Kapasitas pertahanan tubuh dalam mereduksi kerusakan dari serangan fisik musuh. |
| `Speed` | INTEGER | Tingkat kecepatan gerak yang menentukan giliran aksi menyerang dalam gim. |
| `Generation` | INTEGER | Wilayah/Generasi rilis asal mula spesies Pokémon diperkenalkan (Gen 1 - Gen 6). |
| `Legendary` | BOOLEAN | Status biner penanda tingkat kelangkaan kasta Pokémon (*True* jika termasuk Legendaris). |
| `total_power`| INTEGER | Akumulasi total penjumlahan dari seluruh status atribut tempur yang dimiliki Pokémon. |

---

## Fitur Implementasi Utama

1. **Pengolahan dengan Pandas (Bobot 20%)**: Proses *loading*, pembersihan data kosong, filtrasi string tipe, hingga operasi kalkulasi agregat rata-rata status menggunakan pustaka Pandas secara mulus.
2. **Integrasi Matplotlib Tersemat (Bobot 25%)**: Grafik tampil langsung di dalam *window layout* aplikasi PySide6 (*bukan pop-up terpisah*) memanfaatkan *backend integration wrapper*.
3. **Filter & Update Chart Interaktif (Bobot 20%)**: Chart atas secara interaktif dapat diubah modenya dari grafik batang (*Bar Chart*) rata-rata status per elemen menjadi grafik lingkaran (*Pie Chart*) status kelangkaan Pokémon legendaris lewat *Control Box Interface*.
4. **Tabel & Layout Dashboard Responsif (Bobot 20%)**: Kerangka UI menggunakan komponen kontrol `QSplitter` dinamis, menjamin penataan elemen tabel mentah `QTableWidget` beserta grafik tidak tumpang tindih dan presisi saat resolusi layar ditarik/di-*resize*.
5. **Tombol Refresh & Export PNG**: Menyediakan tombol aksi terintegrasi untuk menangkap canvas grafik Matplotlib aktif dan menyimpannya langsung menjadi file gambar berformat `.png` eksternal beresolusi tinggi ke penyimpanan komputer lokal.

---