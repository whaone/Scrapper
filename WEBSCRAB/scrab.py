import requests
from bs4 import BeautifulSoup

# Fungsi untuk melakukan login dan mendapatkan sesi
def login(username, password):
    login_url = 'https://example.com/login'  # Ganti dengan URL login sesuai kebutuhan

    # Data login
    login_data = {
        'username': username,
        'password': password
    }

    # Membuat sesi dan mengirim permintaan login
    session = requests.Session()
    response = session.post(login_url, data=login_data)

    # Memeriksa apakah login berhasil
    if response.ok:
        print("Login berhasil!")
        return session
    else:
        print("Login gagal!")
        return None

# Fungsi untuk melakukan webscraping setelah login
def scrape_data(session):
    # URL target setelah login
    target_url = 'https://example.com/data'  # Ganti dengan URL target sesuai kebutuhan

    # Mengambil halaman setelah login
    response = session.get(target_url)

    # Memeriksa apakah permintaan berhasil
    if response.ok:
        # Menggunakan BeautifulSoup untuk parsing HTML
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Lakukan scraping data di sini
        # Misalnya: data = soup.find('div', {'class': 'data'}).text
        # (Ubah sesuai kebutuhan Anda)

        # Contoh mencetak judul halaman
        print("Judul halaman:", soup.title.text)
    else:
        print("Gagal mendapatkan halaman setelah login")

if __name__ == "__main__":
    # Ganti dengan informasi login Anda
    username = 'your_username'
    password = 'your_password'

    # Melakukan login
    session = login(username, password)

    # Jika login berhasil, lakukan webscraping
    if session:
        scrape_data(session)
