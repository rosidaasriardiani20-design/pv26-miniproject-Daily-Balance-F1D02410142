from PySide6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QPushButton, QTableWidget, QLabel, QHeaderView, QMessageBox, QFrame)
from PySide6.QtCore import Qt

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("DailyBalance - My Budget Bestie")
        self.resize(1100, 800)

        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.layout_utama = QVBoxLayout(self.central_widget)
        self.layout_utama.setContentsMargins(25, 25, 25, 25)

        # Header
        self.header = QHBoxLayout()
        self.label_app = QLabel("daily balance 🎀")
        self.label_app.setObjectName("label_judul")
        self.label_user = QLabel("Rosida Asri | F1D02410142")
        self.label_user.setObjectName("label_user")
        self.header.addWidget(self.label_app)
        self.header.addStretch()
        self.header.addWidget(self.label_user)
        self.layout_utama.addLayout(self.header)

        # Tabel
        self.tabel_transaksi = QTableWidget()
        self.tabel_transaksi.setColumnCount(6)
        self.tabel_transaksi.setHorizontalHeaderLabels(["ID", "Tanggal", "Transaksi", "Kategori", "Tipe", "Nominal"])
        self.tabel_transaksi.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.tabel_transaksi.verticalHeader().setVisible(False)
        self.tabel_transaksi.setSelectionBehavior(QTableWidget.SelectRows)
        self.tabel_transaksi.setShowGrid(False)
        self.layout_utama.addWidget(self.tabel_transaksi)

        # --- FITUR - FITUR ---
        self.summary_layout = QHBoxLayout()
        
        self.label_total_in = QLabel("Total Pemasukan: Rp 0")
        self.label_total_in.setObjectName("summary_in")
        
        self.label_total_out = QLabel("Total Pengeluaran: Rp 0")
        self.label_total_out.setObjectName("summary_out")
        
        self.summary_layout.addWidget(self.label_total_in)
        self.summary_layout.addStretch()
        self.summary_layout.addWidget(self.label_total_out)
        self.layout_utama.addLayout(self.summary_layout)

        # Tombol-tombol
        self.btn_tambah = QPushButton("+ Add New Transaction")
        self.btn_tambah.setObjectName("btn_tambah")
        self.btn_tambah.setFixedHeight(55)
        self.layout_utama.addWidget(self.btn_tambah)

        self.mini_btn_layout = QHBoxLayout()
        self.btn_edit = QPushButton("✏️ Edit Selected")
        self.btn_edit.setObjectName("btn_edit")
        self.btn_edit.setFixedHeight(40)
        self.btn_hapus = QPushButton("🗑️ Delete Selected")
        self.btn_hapus.setObjectName("btn_hapus")
        self.btn_hapus.setFixedHeight(40)
        
        self.mini_btn_layout.addWidget(self.btn_edit)
        self.mini_btn_layout.addWidget(self.btn_hapus)
        self.layout_utama.addLayout(self.mini_btn_layout)