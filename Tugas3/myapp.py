# ================================
# Import Library
# ================================
from flask import Flask, render_template
from flask_mysqldb import MySQL


# ================================
# Inisialisasi Aplikasi Flask
# ================================
app = Flask(__name__)


# ================================
# Konfigurasi Database MySQL
# ================================
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''
app.config['MYSQL_DB'] = 'flaskmysql'


# ================================
# Inisialisasi MySQL
# ================================
mysql = MySQL(app)


# ================================
# Route Utama
# ================================
@app.route('/users')
def home():
    # Membuka koneksi dan menjalankan query
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM users")
    
    # Ambil semua hasil query
    data = cur.fetchall()
    
    # Tutup koneksi
    cur.close()
    
    # Kirim data ke template HTML
    return render_template('home.html', users=data)


# ================================
# Jalankan Server Flask
# ================================
if __name__ == '__main__':
    app.run(debug=True)
