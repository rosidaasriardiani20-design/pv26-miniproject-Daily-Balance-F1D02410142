import sqlite3

class DBHandler:
    def __init__(self):
        self.conn = sqlite3.connect("finance_tracker.db")
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS transaksi (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                tanggal TEXT,
                nama_transaksi TEXT,
                kategori TEXT,
                tipe TEXT,
                nominal REAL
            )
        ''')
        self.conn.commit()

    def insert_data(self, tgl, nama, kat, tipe, nom):
        self.cursor.execute('''
            INSERT INTO transaksi (tanggal, nama_transaksi, kategori, tipe, nominal) 
            VALUES (?, ?, ?, ?, ?)
        ''', (tgl, nama, kat, tipe, nom))
        self.conn.commit()

    def update_data(self, id_trans, tgl, nama, kat, tipe, nom):
        self.cursor.execute('''
            UPDATE transaksi 
            SET tanggal=?, nama_transaksi=?, kategori=?, tipe=?, nominal=? 
            WHERE id=?
        ''', (tgl, nama, kat, tipe, nom, id_trans))
        self.conn.commit()

    def delete_data(self, id_trans):
        self.cursor.execute("DELETE FROM transaksi WHERE id = ?", (id_trans,))
        self.conn.commit()

    def load_all_data(self):
        self.cursor.execute("SELECT * FROM transaksi")
        return self.cursor.fetchall()