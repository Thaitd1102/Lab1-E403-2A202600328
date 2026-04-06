import os
from dotenv import load_dotenv

# Dòng này sẽ đọc file .env và nạp vào os.environ
load_dotenv() 

api_key = os.getenv("OPENAI_API_KEY")

if api_key:
    print(f"✅ Thành công! Đã đọc được Key từ file .env: {api_key[:10]}***")
else:
    print("❌ Vẫn thất bại! Kiểm tra lại tên file .env hoặc vị trí file.")