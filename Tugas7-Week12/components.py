import matplotlib
matplotlib.use('Qt5Agg')  # Menggunakan backend Qt agar stabil di PySide6
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

class CanvasGrafik(FigureCanvas):
    def __init__(self, parent=None, lebar=5, tinggi=4, dpi=100):
        # Inisialisasi gambar figur Matplotlib
        self.figur = Figure(figsize=(lebar, tinggi), dpi=dpi)
        self.sumbu = self.figur.add_subplot(111)
        
        # Atur margin otomatis agar label teks tidak terpotong saat jendela mengecil
        self.figur.tight_layout()
        
        super().__init__(self.figur)
        self.setParent(parent)

    def gambar_bar_chart(self, x_data, y_data, judul="", label_x="", label_y=""):
        self.sumbu.clear()
        
        # Menggambar diagram batang dengan warna gradasi biru estetik
        warna_batang = ['#34495e', '#3498db', '#2ecc71', '#e74c3c']
        pilihan_warna = warna_batang[:len(x_data)] if len(x_data) <= len(warna_batang) else '#3498db'
        
        self.sumbu.bar(x_data, y_data, color=pilihan_warna, edgecolor='black', alpha=0.85)
        
        # Kustomisasi teks judul dan label parameter
        self.sumbu.set_title(judul, fontsize=11, fontweight='bold', pad=10)
        self.sumbu.set_xlabel(label_x, fontsize=9, fontweight='bold')
        self.sumbu.set_ylabel(label_y, fontsize=9, fontweight='bold')
        self.sumbu.grid(axis='y', linestyle='--', alpha=0.5)
        
        # Tampilkan angka di atas setiap batang grafik
        for i, v in enumerate(y_data):
            self.sumbu.text(i, v + (max(y_data)*0.01), f"{v:.1f}" if isinstance(v, float) else str(v), 
                            ha='center', va='bottom', fontsize=8, fontweight='bold')

        self.draw()

    def gambar_pie_chart(self, label_data, ukuran_data, judul=""):
        self.sumbu.clear()
        
        # Menghindari error pembagian nol jika data kosong
        if sum(ukuran_data) == 0:
            self.sumbu.text(0.5, 0.5, "Tidak Ada Data Kelompok", ha='center', va='center')
            self.draw()
            return
            
        warna_pie = ['#ecf0f1', '#f1c40f'] # Silver untuk normal, Gold untuk Legendary
        self.sumbu.pie(ukuran_data, labels=label_data, autopct='%1.1f%%', 
                       startangle=140, colors=warna_pie, wedgeprops={'edgecolor': 'black', 'linewidth': 1})
        self.sumbu.set_title(judul, fontsize=11, fontweight='bold', pad=10)
        self.sumbu.axis('equal')  # Memastikan diagram berbentuk bulat lingkaran penuh
        
        self.draw()

    def simpan_ke_png(self, nama_file="output_grafik.png"):
        # Menyimpan grafik aktif menjadi file gambar PNG berkualitas tinggi
        self.figur.savefig(nama_file, bbox_inches='tight', dpi=200)