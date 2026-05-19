import pandas as pd
import os

class PokemonLoader:
    def __init__(self, nama_file="pokemon.csv"):
        # Mencari letak file pokemon.csv di folder utama proyek
        self.path_file = nama_file
        if not os.path.exists(self.path_file):
            # Fallback jika dijalankan dari dalam subfolder core/
            self.path_file = os.path.join(os.path.dirname(os.path.dirname(__file__)), nama_file)
            
        self.data = self._muat_dan_bersihkan_data()

    def _muat_dan_bersihkan_data(self):
        try:
            # Membaca data CSV asli
            df = pd.read_csv(self.path_file)
            
            # Memastikan kolom total_power ada; jika belum, hitung manual dari atribut dasar
            if 'total_power' not in df.columns:
                df['total_power'] = df['HP'] + df['Attack'] + df['Defense'] + df['Speed']
                
            return df
        except Exception as e:
            print(f"Gagal memuat dataset CSV: {e}")
            # Membuat DataFrame kosong cadangan agar aplikasi tidak langsung crash jika file hilang
            return pd.DataFrame(columns=['index_name', 'Name', 'Type 1', 'Type 2', 'HP', 'Attack', 'Defense', 'Speed', 'Generation', 'Legendary', 'total_power'])

    def ambil_opsi_tipe(self):
        # Ambil semua tipe unik dari kolom 'Type 1' untuk menu dropdown filter
        if self.data.empty:
            return ["Semua"]
        tipe_unik = sorted(self.data['Type 1'].dropna().unique().tolist())
        return ["Semua"] + tipe_unik

    def saring_data(self, tipe_elemen="Semua"):
        if self.data.empty:
            return self.data
        if tipe_elemen == "Semua":
            return self.data
        # Memfilter baris berdasarkan elemen Type 1 yang dipilih user
        return self.data[self.data['Type 1'] == tipe_elemen]