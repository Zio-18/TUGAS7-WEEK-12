import sys
import pandas as pd
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QTableWidget, QTableWidgetItem, 
                             QPushButton, QComboBox, QLabel, QHeaderView, 
                             QSplitter, QFrame, QMessageBox)
from PySide6.QtCore import Qt

# Mengimpor modul buatan dari folder core dan ui
from data_loader import PokemonLoader
from components import CanvasGrafik

class WindowUtama(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Aplikasi Dashboard Analisis Statistik Pokémon")
        self.setMinimumSize(1200, 750)
        
        # Memuat engine data loader
        self.data_manager = PokemonLoader()
        
        self.init_tampilan()
        self.muat_ulang_dashboard()

    def init_tampilan(self):
        widget_pusat = QWidget()
        self.setCentralWidget(widget_pusat)
        layout_induk = QVBoxLayout(widget_pusat)
        
        # ------------------ PANEL CONTROL BAR (ATAS) ------------------
        panel_atas = QFrame()
        panel_atas.setFrameShape(QFrame.StyledPanel)
        layout_atas = QHBoxLayout(panel_atas)
        
        layout_atas.addWidget(QLabel("<b>Pilih Tipe Elemen:</b>"))
        self.cb_filter = QComboBox()
        self.cb_filter.addItems(self.data_manager.ambil_opsi_tipe())
        self.cb_filter.currentTextChanged.connect(self.muat_ulang_dashboard)
        layout_atas.addWidget(self.cb_filter)
        
        layout_atas.addWidget(QLabel("<b>Model Grafik 1:</b>"))
        self.cb_jenis_chart = QComboBox()
        self.cb_jenis_chart.addItems(["Bar Chart (Kekuatan Tempur)", "Pie Chart (Rasio Kelangkaan)"])
        self.cb_jenis_chart.currentTextChanged.connect(self.sinkronisasi_grafik)
        layout_atas.addWidget(self.cb_jenis_chart)
        
        layout_atas.addStretch()
        
        self.btn_muat = QPushButton("🔄 Refresh Tampilan")
        self.btn_muat.clicked.connect(self.muat_ulang_dashboard)
        layout_atas.addWidget(self.btn_muat)
        
        self.btn_unduh_png = QPushButton("💾 Export PNG")
        self.btn_unduh_png.clicked.connect(self.jalankan_export)
        layout_atas.addWidget(self.btn_unduh_png)
        
        layout_induk.addWidget(panel_atas)
        
        # ------------------ WORKSPACE LAYOUT (RESPONSIF SPLITTER) ------------------
        splitter_tengah = QSplitter(Qt.Horizontal)
        
        # Sisi Kiri - Data Tabel & Ringkasan Singkat
        panel_kiri = QWidget()
        layout_kiri = QVBoxLayout(panel_kiri)
        layout_kiri.setContentsMargins(0, 0, 0, 0)
        
        self.txt_ringkasan = QLabel("Menghitung data...")
        self.txt_ringkasan.setStyleSheet("font-size: 13px; font-weight: bold; color: #2c3e50; padding: 4px;")
        layout_kiri.addWidget(self.txt_ringkasan)
        
        self.tabel_data = QTableWidget()
        self.kolom_header = ["ID", "Nama Pokémon", "Type 1", "Type 2", "HP", "Attack", "Defense", "Speed", "Legendary", "Total Power"]
        self.tabel_data.setColumnCount(len(self.kolom_header))
        self.tabel_data.setHorizontalHeaderLabels(self.kolom_header)
        self.tabel_data.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.tabel_data.setSelectionBehavior(QTableWidget.SelectRows)
        layout_kiri.addWidget(self.tabel_data)
        
        splitter_tengah.addWidget(panel_kiri)
        
        # Sisi Kanan - Kontainer Grafik Matplotlib Vertikal
        panel_kanan = QWidget()
        layout_kanan = QVBoxLayout(panel_kanan)
        layout_kanan.setContentsMargins(0, 0, 0, 0)
        
        splitter_grafik_vertikal = QSplitter(Qt.Vertical)
        self.layout_grafik_1 = CanvasGrafik()
        self.layout_grafik_2 = CanvasGrafik()
        
        splitter_grafik_vertikal.addWidget(self.layout_grafik_1)
        splitter_grafik_vertikal.addWidget(self.layout_grafik_2)
        
        layout_kanan.addWidget(splitter_grafik_vertikal)
        splitter_tengah.addWidget(panel_kanan)
        
        splitter_tengah.setSizes([550, 650])
        layout_induk.addWidget(splitter_tengah)

    # ------------------ DASHBOARD CONTROLLER LOGIC ------------------
    def muat_ulang_dashboard(self):
        elemen_terpilih = self.cb_filter.currentText()
        self.data_terfilter = self.data_manager.saring_data(tipe_elemen=elemen_terpilih)
        
        # Kosongkan baris tabel sebelum diisi ulang data baru
        self.tabel_data.setRowCount(0)
        
        for _, baris in self.data_terfilter.iterrows():
            self.tabel_data.insertRow(self.tabel_data.rowCount())
            
            # Memetakan data kolom secara presisi dari file CSV Pokémon
            susunan_sel = [
                str(baris['index_name']),
                str(baris['Name']),
                str(baris['Type 1']),
                str(baris['Type 2']) if pd.notna(baris['Type 2']) else "-",
                str(baris['HP']),
                str(baris['Attack']),
                str(baris['Defense']),
                str(baris['Speed']),
                "Yes" if baris['Legendary'] is True or str(baris['Legendary']).strip().lower() == "true" else "No",
                str(baris['total_power'])
            ]
            
            for indeks_kolom, nilai_teks in enumerate(susunan_sel):
                item_tabel = QTableWidgetItem(nilai_teks)
                # Set format rata kanan untuk data bertipe numerik / ID angka
                if indeks_kolom in [0, 4, 5, 6, 7, 9]:
                    item_tabel.setTextAlignment(Qt.AlignRight | Qt.AlignVCenter)
                else:
                    item_tabel.setTextAlignment(Qt.AlignLeft | Qt.AlignVCenter)
                self.tabel_data.setItem(self.tabel_data.rowCount() - 1, indeks_kolom, item_tabel)

        # Memperbarui teks info statistik di atas tabel
        total_spesies = len(self.data_terfilter)
        rata_kekuatan = self.data_terfilter['total_power'].mean() if total_spesies > 0 else 0
        self.txt_ringkasan.setText(
            f"Spesies Terhitung: {total_spesies} Baris | Rataan Total Power: {rata_kekuatan:.1f} Poin"
        )
        
        self.sinkronisasi_grafik()

    def sinkronisasi_grafik(self):
        if self.data_terfilter.empty:
            return

        tipe_saringan = self.cb_filter.currentText()
        
        # Logika Pengisian Grafik 1 (Atas)
        if "Bar Chart" in self.cb_jenis_chart.currentText():
            rata_status = self.data_terfilter[['HP', 'Attack', 'Defense', 'Speed']].mean()
            self.layout_grafik_1.gambar_bar_chart(
                x_data=rata_status.index.tolist(),
                y_data=rata_status.values.tolist(),
                judul=f"Nilai Tengah Atribut Tempur Pokémon (Tipe: {tipe_saringan})",
                label_x="Atribut Karakter",
                label_y="Skala Nilai"
            )
        else:
            # Konversi kolom Legendary ke tipe bool untuk akurasi kalkulasi value_counts
            status_legenda = self.data_terfilter['Legendary'].astype(str).str.strip().str.lower() == 'true'
            hitung_kelangkaan = status_legenda.value_counts()
            
            jumlah_normal = hitung_kelangkaan.get(False, 0)
            jumlah_legend = hitung_kelangkaan.get(True, 0)
            
            label_opsi = [f"Normal ({jumlah_normal})", f"Legendary ({jumlah_legend})"]
            distribusi_angka = [jumlah_normal, jumlah_legend]
            
            self.layout_grafik_1.gambar_pie_chart(
                label_data=label_opsi,
                ukuran_data=distribusi_angka,
                judul=f"Rasio Perbandingan Kelompok Pokémon Legendaris ({tipe_saringan})"
            )

        # Logika Pengisian Grafik 2 (Bawah) - Distribusi Berdasarkan Kuantitas Per Generasi
        sebaran_generasi = self.data_terfilter['Generation'].value_counts().sort_index()
        label_generasi = [f"Gen {int(g)}" for g in sebaran_generasi.index.tolist()]
        self.layout_grafik_2.gambar_bar_chart(
            x_data=label_generasi,
            y_data=sebaran_generasi.values.tolist(),
            judul=f"Distribusi Kuantitas Spesies Menurut Generasi Game (Tipe: {tipe_saringan})",
            label_x="Generasi Asal",
            label_y="Jumlah Pokémon"
        )

    def jalankan_export(self):
        try:
            nama_file_output = "output_analisis_grafik.png"
            self.layout_grafik_1.simpan_ke_png(nama_file_output)
            QMessageBox.information(self, "Berhasil", f"Grafik berhasil diekspor sebagai file gambar:\n{nama_file_output}")
        except Exception as e:
            QMessageBox.critical(self, "Gagal Ekspor", f"Terjadi kesalahan saat menyimpan gambar: {e}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle('Fusion')  # Memastikan tampilan seragam dan bersih di OS Windows/Mac/Linux
    
    jendela_aplikasi = WindowUtama()
    jendela_aplikasi.show()
    sys.exit(app.exec())