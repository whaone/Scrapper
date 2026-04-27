import telegram
from telegram.ext import Updater, CommandHandler
import gspread
from oauth2client.service_account import ServiceAccountCredentials

# Fungsi untuk menangani perintah /start
def start(update, context):
    user = update.message.from_user
    update.message.reply_text(f"Selamat datang, {user.first_name}!")

# Fungsi untuk menangani perintah /data
def get_data(update, context):
    # Menggunakan gspread untuk mengakses spreadsheet
    scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
    creds = ServiceAccountCredentials.from_json_keyfile_name("credentials.json", scope)
    client = gspread.authorize(creds)
    sheet = client.open("Nama_Spreadsheet").sheet1

    # Mendapatkan data dari spreadsheet
    data = sheet.get_all_records()
    update.message.reply_text(f"Data dari spreadsheet:\n{data}")

def main():
    # Token bot dari @BotFather
    updater = Updater("TOKEN_BOT", use_context=True)

    # Menambahkan handler perintah /start dan /data
    dp = updater.dispatcher
    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(CommandHandler("data", get_data))

    # Memulai bot
    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()
