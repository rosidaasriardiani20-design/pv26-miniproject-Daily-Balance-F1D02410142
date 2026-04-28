from PySide6.QtWidgets import (QDialog, QVBoxLayout, QFormLayout, QLineEdit, 
                             QDateEdit, QComboBox, QRadioButton, QHBoxLayout, 
                             QPushButton, QButtonGroup, QLabel)
from PySide6.QtCore import QDate

class InputDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Transaction Detail 🎀")
        self.setMinimumWidth(400)
        self.layout = QVBoxLayout(self)
        self.form = QFormLayout()

        self.tgl = QDateEdit(calendarPopup=True)
        self.tgl.setDate(QDate.currentDate())
        self.form.addRow(QLabel("Tanggal:"), self.tgl)

        self.group_tipe = QButtonGroup(self)
        self.radio_in = QRadioButton("Pemasukan")
        self.radio_out = QRadioButton("Pengeluaran")
        self.radio_out.setChecked(True)
        self.group_tipe.addButton(self.radio_in)
        self.group_tipe.addButton(self.radio_out)
        
        layout_radio = QHBoxLayout()
        layout_radio.addWidget(self.radio_in)
        layout_radio.addWidget(self.radio_out)
        self.form.addRow(QLabel("Tipe:"), layout_radio)

        self.nama = QLineEdit()
        self.form.addRow(QLabel("Nama:"), self.nama)

        self.kat = QComboBox()
        self.form.addRow(QLabel("Kategori:"), self.kat)

        self.nom = QLineEdit()
        self.nom.setPlaceholderText("Contoh: 50000")
        self.form.addRow(QLabel("Nominal:"), self.nom)

        self.layout.addLayout(self.form)
        self.btn_ok = QPushButton("Save Transaction ✨")
        self.btn_ok.setObjectName("btn_save")
        self.btn_ok.setFixedHeight(45)
        self.btn_ok.clicked.connect(self.accept)
        self.layout.addWidget(self.btn_ok)

        self.radio_in.toggled.connect(self.update_ui)
        self.update_ui()

    def update_ui(self):
        self.kat.clear()
        if self.radio_in.isChecked():
            self.nama.setPlaceholderText("Dapat uang dari mana?")
            self.kat.addItems(["Gaji", "Transferan", "Hadiah", "Lainnya"])
        else:
            self.nama.setPlaceholderText("Beli apa hari ini?")
            self.kat.addItems(["Makanan", "Transportasi", "Skincare", "Kuliah", "Lainnya"])

    def set_data(self, tgl_str, nama, kat, tipe, nominal):
        self.tgl.setDate(QDate.fromString(tgl_str, "yyyy-MM-dd"))
        if tipe == "Pemasukan":
            self.radio_in.setChecked(True)
        else:
            self.radio_out.setChecked(True)
        self.update_ui()
        self.nama.setText(nama)
        self.kat.setCurrentText(kat)
        self.nom.setText(str(nominal).replace(".0", ""))

    def get_data(self):
        return {
            "tanggal": self.tgl.date().toString("yyyy-MM-dd"),
            "nama": self.nama.text(),
            "kategori": self.kat.currentText(),
            "tipe": "Pemasukan" if self.radio_in.isChecked() else "Pengeluaran",
            "nominal": self.nom.text()
        }