# Laptop Energy Monitor

Ứng dụng desktop viết bằng Python để theo dõi tình trạng pin laptop, mức sử dụng CPU/RAM và ghi lại lịch sử hoạt động bằng SQLite.

## Tính năng

- Hiển thị phần trăm pin và trạng thái sạc.
- Theo dõi mức sử dụng CPU và RAM.
- Ước tính công suất CPU dựa trên tên CPU, hậu tố và mức sử dụng CPU.
- Đọc dung lượng pin thiết kế và dung lượng sạc đầy từ báo cáo pin của Windows.
- Lưu lịch sử pin và công suất ước tính vào SQLite.
- Xem lịch sử, sao lưu/xóa dữ liệu và xem thống kê theo ngày.

## Công nghệ

- Python
- Tkinter / ttk
- psutil
- Matplotlib
- SQLite
- PowerShell và `powercfg` (Windows)

## Yêu cầu

- Windows, do chức năng nhận diện CPU và đọc báo cáo pin sử dụng PowerShell và `powercfg`.
- Python 3.
## link github 
https://github.com/VKienvuive/Demo_app
## Cài đặt và chạy

Giải nén và mở terminal trong thư mục Demo_app chứa main.py.

Tạo môi trường ảo (khuyến nghị):

```bash
python -m venv .venv
.venv\Scripts\activate
```

Cài thư viện:

```bash
pip install -r requirements.txt
```

Chạy ứng dụng:

```bash
python main.py
```

Ứng dụng tự tạo `history.db` trong thư mục chạy khi khởi động. File cơ sở dữ liệu này được Git bỏ qua để tránh đưa dữ liệu sử dụng cá nhân lên repository.

## Lưu ý về độ chính xác

Công suất CPU hiển thị là giá trị ước tính theo công thức của ứng dụng và bảng quy tắc hậu tố CPU, không phải số đo công suất thực tế trực tiếp từ cảm biến phần cứng. Kết quả có thể khác tùy mẫu CPU và giới hạn điện năng của laptop.

## Cấu trúc dự án

```text
Demo_app/
├── main.py
├── config.py
├── database.py
├── hardware.py
├── tabs.py
├── ui_widgets.py
├── requirements.txt
├── .gitignore
├── README.md
```

## Tác giả
Vũ Trung Kiên
Dự án cá nhân – Laptop Energy Monitor.