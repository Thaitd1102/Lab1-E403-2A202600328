# Ngày 1 — Bài Tập & Phản Ánh
## Nền Tảng LLM API | Phiếu Thực Hành

**Thời lượng:** 1:30 giờ  
**Cấu trúc:** Lập trình cốt lõi (60 phút) → Bài tập mở rộng (30 phút)

---

## Phần 1 — Lập Trình Cốt Lõi (0:00–1:00)

Chạy các ví dụ trong Google Colab tại: https://colab.research.google.com/drive/172zCiXpLr1FEXMRCAbmZoqTrKiSkUERm?usp=sharing

Triển khai tất cả TODO trong `template.py`. Chạy `pytest tests/` để kiểm tra tiến độ.

**Điểm kiểm tra:** Sau khi hoàn thành 4 nhiệm vụ, chạy:
```bash
python template.py
```
Bạn sẽ thấy output so sánh phản hồi của GPT-4o và GPT-4o-mini.

---

## Phần 2 — Bài Tập Mở Rộng (1:00–1:30)

### Bài tập 2.1 — Độ Nhạy Của Temperature
Gọi `call_openai` với các giá trị temperature 0.0, 0.5, 1.0 và 1.5 sử dụng prompt **"Hãy kể cho tôi một sự thật thú vị về Việt Nam."**

**Bạn nhận thấy quy luật gì qua bốn phản hồi?** (2–3 câu)
> *Khi temperature tăng từ 0.0 đến 1.5, câu trả lời chuyển từ trạng thái nhất quán, chính xác và súc tích sang trạng thái phong phú, sáng tạo và cuối cùng là thiếu kiểm soát (loạn ngôn). Ở mức 0.0, AI thường đưa ra cùng một sự thật (ví dụ: về Vịnh Hạ Long), nhưng ở mức 1.5, cấu trúc câu có thể bị phá vỡ hoặc đưa ra các thông tin kỳ quặc.*

**Bạn sẽ đặt temperature bao nhiêu cho chatbot hỗ trợ khách hàng, và tại sao?**
> *Mức đặt: Khoảng 0.0 đến 0.3.*
*Lý do: Chatbot hỗ trợ khách hàng cần sự chính xác, ổn định và tin cậy. Việc đặt temperature thấp giúp hạn chế tình trạng AI "vẽ" thêm thông tin (hallucination) và đảm bảo các câu trả lời về chính sách, giá cả luôn đồng nhất cho mọi khách hàng.*

---

### Bài tập 2.2 — Đánh Đổi Chi Phí
Xem xét kịch bản: 10.000 người dùng hoạt động mỗi ngày, mỗi người thực hiện 3 lần gọi API, mỗi lần trung bình ~350 token.

**Ước tính xem GPT-4o đắt hơn GPT-4o-mini bao nhiêu lần cho workload này:**
> *Phân tích: Dựa trên bảng giá trong code: GPT-4o ($0.010/1K) và GPT-4o-mini ($0.0006/1K).*
*Kết luận: Với cùng một workload (10.000 user x 3 lần x 350 token), việc sử dụng GPT-4o sẽ khiến ngân sách của bạn tốn kém hơn khoảng 16.7 lần so với bản Mini.*

**Mô tả một trường hợp mà chi phí cao hơn của GPT-4o là xứng đáng, và một trường hợp GPT-4o-mini là lựa chọn tốt hơn:**
> *Khi cần xử lý các tác vụ yêu cầu tư duy phức tạp, lập luận logic đa bước, hoặc viết code chuyên sâu. Ví dụ: Một chatbot tư vấn luật pháp hoặc phân tích báo cáo tài chính chi tiết.*
*Khi triển khai các tác vụ đơn giản, lặp đi lặp lại với số lượng lớn (high volume). Ví dụ: Phân loại cảm xúc bình luận (Sentiment Analysis), tóm tắt email ngắn, hoặc chatbot trả lời các câu hỏi thường gặp (FAQ) đơn giản.*
---

### Bài tập 2.3 — Trải Nghiệm Người Dùng với Streaming
**Streaming quan trọng nhất trong trường hợp nào, và khi nào thì non-streaming lại phù hợp hơn?** (1 đoạn văn)
> *Streaming quan trọng nhất: Khi xây dựng các ứng dụng Chatbot tương tác trực tiếp với con người. Người dùng thường thiếu kiên nhẫn khi phải đợi 5-10 giây để thấy toàn bộ câu trả lời; Streaming giúp họ có thể đọc ngay từ những từ đầu tiên, tạo cảm giác hệ thống đang hoạt động nhanh và "thông minh" hơn.*

*Non-streaming phù hợp hơn: Khi chạy các tác vụ xử lý ngầm (Background jobs) hoặc API-to-API. Ví dụ: Hệ thống tự động phân loại 1000 bài báo, trích xuất dữ liệu từ hóa đơn vào database, hoặc khi kết quả đầu ra của AI cần được một hàm lập trình khác xử lý toàn bộ trước khi hiển thị (như xuất file JSON sạch).*


