import requests
from bs4 import BeautifulSoup

# Fungsi untuk melakukan login dan mendapatkan sesi
def login(username, password):
    login_url = 'https://ibank.bri.co.id/cms/Logon.aspx'  # Ganti dengan URL login sesuai kebutuhan

    # Data login
    login_data = {
        'id': id,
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

# Fungsi untuk mengunduh file
def download_file(session, file_url, save_path):
    response = session.get(file_url)

    if response.ok:
        with open(save_path, 'wb') as file:
            file.write(response.content)
        print(f"File berhasil diunduh ke: {save_path}")
    else:
        print("Gagal mengunduh file")

# Fungsi untuk melakukan webscraping setelah login
def scrape_data(file_path):
    # Buka file yang telah diunduh
    with open(file_path, 'r') as file:
        content = file.read()

    # Menggunakan BeautifulSoup untuk parsing HTML
    soup = BeautifulSoup(content, 'html.parser')

    # Lakukan scraping data di sini
    # Misalnya: data = soup.find('div', {'class': 'data'}).text
    # (Ubah sesuai kebutuhan Anda)

    # Contoh mencetak judul halaman
    print("Judul halaman:", soup.title.text)

if __name__ == "__main__":
    # Ganti dengan informasi login Anda
    id  = 'PONPES KEDUNGLO'
    username = 'JAZULI'
    password = 'B3nd4h4r4'

    # Melakukan login
    session = login(username, password)

    # Jika login berhasil, unduh file dan lakukan scraping
    if session:
        # Ganti dengan URL file yang akan diunduh
        file_url = 'https://ibank.bri.co.id/cms/Main.aspx'
        save_path = 'datafile.html'

        # Unduh file
        download_file(session, file_url, save_path)

        # Lakukan scraping setelah itu
        scrape_data(save_path)
