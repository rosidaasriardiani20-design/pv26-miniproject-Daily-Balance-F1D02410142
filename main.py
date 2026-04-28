import sys, os
from PySide6.QtWidgets import QApplication, QTableWidgetItem, QMessageBox
from PySide6.QtCore import Qt
from database.db_handler import DBHandler
from ui.main_window import MainWindow
from ui.input_dialog import InputDialog

class DailyBalanceApp:
    def __init__(self):
        self.app = QApplication(sys.argv)
        path = os.path.join(os.path.dirname(__file__), "assets", "style.qss")
        if os.path.exists(path):
            with open(path, "r") as f: self.app.setStyleSheet(f.read())

        self.db = DBHandler()
        self.window = MainWindow()
        
        self.window.btn_tambah.clicked.connect(self.tambah)
        self.window.btn_edit.clicked.connect(self.edit)
        self.window.btn_hapus.clicked.connect(self.hapus)
        
        self.refresh_tabel()
        self.window.show()
        sys.exit(self.app.exec())

    def refresh_tabel(self):
        self.window.tabel_transaksi.setRowCount(0)
        data_db = self.db.load_all_data()
        
        total_in = 0
        total_out = 0

        for i, row in enumerate(data_db):
            self.window.tabel_transaksi.insertRow(i)
            nom_val = float(row[5])
            tipe_val = row[4]

            # Hitung Total
            if tipe_val == "Pemasukan":
                total_in += nom_val
            else:
                total_out += nom_val

            for j, val in enumerate(row):
                if j == 5: 
                    display_val = "Rp {:,.0f}".format(nom_val).replace(",", ".")
                else:
                    display_val = str(val)
                item = QTableWidgetItem(display_val)
                item.setTextAlignment(Qt.AlignCenter)
                self.window.tabel_transaksi.setItem(i, j, item)

        # Update Label Total di UI
        self.window.label_total_in.setText(f"Total Pemasukan: Rp {total_in:,.0f}".replace(",", "."))
        self.window.label_total_out.setText(f"Total Pengeluaran: Rp {total_out:,.0f}".replace(",", "."))

    def tambah(self):
        d = InputDialog(self.window)
        if d.exec():
            res = d.get_data()
            raw_nom = "".join(filter(str.isdigit, res['nominal']))
            if raw_nom == "": return
            self.db.insert_data(res['tanggal'], res['nama'], res['kategori'], res['tipe'], float(raw_nom))
            self.refresh_tabel()

    def edit(self):
        baris = self.window.tabel_transaksi.currentRow()
        if baris < 0: return
        id_data = self.window.tabel_transaksi.item(baris, 0).text()
        tgl_lama = self.window.tabel_transaksi.item(baris, 1).text()
        nama_lama = self.window.tabel_transaksi.item(baris, 2).text()
        kat_lama = self.window.tabel_transaksi.item(baris, 3).text()
        tipe_lama = self.window.tabel_transaksi.item(baris, 4).text()
        nom_lama = self.window.tabel_transaksi.item(baris, 5).text().replace("Rp ", "").replace(".", "")

        d = InputDialog(self.window)
        d.set_data(tgl_lama, nama_lama, kat_lama, tipe_lama, nom_lama)
        if d.exec():
            res = d.get_data()
            raw_nom = "".join(filter(str.isdigit, res['nominal']))
            self.db.update_data(id_data, res['tanggal'], res['nama'], res['kategori'], res['tipe'], float(raw_nom))
            self.refresh_tabel()

    def hapus(self):
        baris = self.window.tabel_transaksi.currentRow()
        if baris < 0: return
        id_data = self.window.tabel_transaksi.item(baris, 0).text()
        if QMessageBox.question(self.window, "Hapus", "Yakin?") == QMessageBox.Yes:
            self.db.delete_data(id_data)
            self.refresh_tabel()

if __name__ == "__main__":
    DailyBalanceApp()