import schedule
import time
from datetime import datetime
from telegram import Bot

# TOKEN và CHAT_ID từ bạn cung cấp
TOKEN = '7829487736:AAGITuknMawVMglZA0vnFJr_rmk3jXzt_RY'  # Bot token
CHAT_ID = 957306386  # Chat ID của bạn

bot = Bot(token=TOKEN)

# Dữ liệu bảng lạnh (từ bảng chúng ta)
data = {
    'Thứ 2': {
        'đầu': '4', 'list_đầu': '40 41 42 43 44 45 46 47 48 49',
        'đuôi': '1', 'list_đuôi': '01 11 21 31 41 51 61 71 81 91',
        'giao': '41'
    },
    'Thứ 3': {
        'đầu': '1', 'list_đầu': '10 11 12 13 14 15 16 17 18 19',
        'đuôi': '7', 'list_đuôi': '07 17 27 37 47 57 67 77 87 97',
        'giao': '17'
    },
    'Thứ 4': {
        'đầu': '4', 'list_đầu': '40 41 42 43 44 45 46 47 48 49',
        'đuôi': '1', 'list_đuôi': '01 11 21 31 41 51 61 71 81 91',
        'giao': '41'
    },
    'Thứ 5': {
        'đầu': '1', 'list_đầu': '10 11 12 13 14 15 16 17 18 19',
        'đuôi': '7', 'list_đuôi': '07 17 27 37 47 57 67 77 87 97',
        'giao': '17'
    },
    'Thứ 6': {
        'đầu': '2', 'list_đầu': '20 21 22 23 24 25 26 27 28 29',
        'đuôi': '5', 'list_đuôi': '05 15 25 35 45 55 65 75 85 95',
        'giao': '25'
    },
    'Thứ 7': {
        'đầu': '8', 'list_đầu': '80 81 82 83 84 85 86 87 88 89',
        'đuôi': '1', 'list_đuôi': '01 11 21 31 41 51 61 71 81 91',
        'giao': '81'
    },
    'Chủ Nhật': {
        'đầu': '1', 'list_đầu': '10 11 12 13 14 15 16 17 18 19',
        'đuôi': '3', 'list_đuôi': '03 13 23 33 43 53 63 73 83 93',
        'giao': '13'
    }
}

def get_thu_vn():
    thu_en = datetime.now().strftime('%A')
    map_thu = {
        'Monday': 'Thứ 2',
        'Tuesday': 'Thứ 3',
        'Wednesday': 'Thứ 4',
        'Thursday': 'Thứ 5',
        'Friday': 'Thứ 6',
        'Saturday': 'Thứ 7',
        'Sunday': 'Chủ Nhật'
    }
    return map_thu.get(thu_en, 'Không xác định')

def send_daily_numbers():
    thu = get_thu_vn()
    if thu not in data:
        message = f"Hôm nay {thu} - Không có dữ liệu lạnh."
    else:
        d = data[thu]
        message = f"📅 Hôm nay {thu} ({datetime.now().strftime('%d/%m/%Y')})\n\n"
        message += f"🔴 Đầu lạnh nhất: {d['đầu']} → {d['list_đầu']}\n"
        message += f"🔴 Đuôi lạnh nhất: {d['đuôi']} → {d['list_đuôi']}\n"
        message += f"⭐ Giao thoa lạnh (ưu tiên): {d['giao']}\n\n"
        message += "Chúc may mắn! 🍀 (Dữ liệu dựa trên thống kê 1 năm, chỉ mang tính tham khảo)"

    bot.send_message(chat_id=CHAT_ID, text=message)
    print(f"Đã gửi cho {thu}: {message[:50]}...")  # Log console

# Lên lịch gửi hàng ngày lúc 8:00 sáng (giờ +07 VN)
schedule.every().day.at("08:00").do(send_daily_numbers)

print("Bot đang chạy... Nhấn Ctrl+C để dừng.")

while True:
    schedule.run_pending()
    time.sleep(60)  # Kiểm tra mỗi phút
