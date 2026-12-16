# ⚡ Laptop Energy Monitor

**Ứng dụng giám sát và phân tích điện năng tiêu thụ của Laptop bằng Python.**

Laptop Energy Monitor là một dự án cá nhân được phát triển bằng Python, với mục tiêu theo dõi tình trạng pin, giám sát mức sử dụng tài nguyên hệ thống và ước tính công suất tiêu thụ điện năng của laptop theo thời gian thực.

Ứng dụng cung cấp giao diện trực quan, cho phép người dùng theo dõi mức pin, công suất CPU ước tính, tình trạng sức khỏe pin, lưu trữ lịch sử sử dụng và phân tích dữ liệu thông qua biểu đồ thống kê.

---

## 📸 Giới thiệu dự án

Laptop Energy Monitor hướng đến việc giúp người dùng hiểu rõ hơn về tình trạng hoạt động và mức tiêu thụ năng lượng của laptop.

Thay vì chỉ hiển thị phần trăm pin thông thường, ứng dụng kết hợp dữ liệu phần cứng, thông tin CPU và lịch sử sử dụng để đưa ra những phân tích về mức độ hao pin và điện năng tiêu thụ.

## ✨ Tính năng chính

### 1. ⚡ Giám sát hệ thống (Real-time Monitoring)

- Theo dõi phần trăm pin hiện tại.
- Hiển thị thời gian sử dụng pin còn lại (nếu hệ thống cung cấp).
- Hiển thị trạng thái đang sạc hoặc đang sử dụng pin.
- Ước tính công suất tiêu thụ của CPU.
- Theo dõi mức sử dụng CPU và RAM.
- Cập nhật dữ liệu định kỳ mỗi 2 giây.
- Cảnh báo khi dung lượng pin xuống mức 20% hoặc thấp hơn.

### 2. 🔋 Phân tích sức khỏe pin (Battery Health)

- Trích xuất báo cáo pin từ Windows bằng `powercfg /batteryreport`.
- Đọc dung lượng pin thiết kế (Design Capacity).
- Đọc dung lượng sạc đầy hiện tại (Full Charge Capacity).
- Tính toán phần trăm sức khỏe pin.

Công thức tính:

`Battery Health = (Full Charge Capacity / Design Capacity) × 100%`

Đánh giá tình trạng pin:

| Sức khỏe pin | Đánh giá |
|---|---|
| ≥ 80% | Tốt |
| 50% – dưới 80% | Trung bình |
| < 50% | Kém |

### 3. 📋 Lưu trữ lịch sử (History Tracking)

- Tự động lưu dữ liệu pin vào SQLite.
- Ghi nhận thời gian, phần trăm pin, công suất ước tính và trạng thái sạc.
- Tự động ghi dữ liệu mỗi 10 giây.
- Hiển thị lịch sử sử dụng pin.
- Làm mới dữ liệu lịch sử.
- Sao lưu cơ sở dữ liệu.
- Cho phép xóa toàn bộ lịch sử khi cần thiết.

### 4. 📈 Thống kê và phân tích (Data Analytics)

- Lựa chọn ngày cần phân tích.
- Hiển thị biểu đồ biến động dung lượng pin.
- Hiển thị biểu đồ công suất tiêu thụ theo thời gian.
- Đánh dấu ngưỡng pin yếu trên biểu đồ.
- Phân tích tốc độ hao pin theo phần trăm mỗi giờ.
- Ước tính thời gian sử dụng pin từ 100% đến hết.
- Thống kê mức pin thấp nhất trong ngày.
- Tính công suất trung bình và điện năng tiêu thụ ước tính.

---

## 🛠️ Công nghệ sử dụng

| Công nghệ | Vai trò |
|---|---|
| Python | Ngôn ngữ lập trình chính |
| Tkinter | Xây dựng giao diện đồ họa |
| SQLite3 | Lưu trữ dữ liệu lịch sử |
| psutil | Theo dõi CPU, RAM và thông tin pin |
| Matplotlib | Trực quan hóa dữ liệu bằng biểu đồ |
| PowerShell | Truy xuất thông tin CPU |
| Windows Powercfg | Lấy báo cáo tình trạng pin |

## 📂 Cấu trúc dự án

```text
Laptop-Energy-Monitor/
│
├── main.py              # File chạy chính, điều phối ứng dụng
├── config.py            # Cấu hình hệ thống, màu sắc,
│                        # ngưỡng cảnh báo và trạng thái
├── hardware.py          # Truy xuất thông tin phần cứng,
│                        # CPU và sức khỏe pin
├── database.py          # Xử lý SQLite và dữ liệu lịch sử
├── tabs.py              # Xây dựng các tab giao diện,
│                        # biểu đồ và phân tích
├── ui_widgets.py        # Các thành phần giao diện dùng chung
├── history.db           # Cơ sở dữ liệu lịch sử
└── README.md            # Tài liệu giới thiệu dự án
```

## 🚀 Hướng dẫn cài đặt

### 1. Yêu cầu hệ thống

- Windows 10 hoặc Windows 11.
- Python 3.9 trở lên.
- Laptop có pin để sử dụng đầy đủ các chức năng giám sát.
- Hỗ trợ PowerShell và Windows Powercfg.

### 2. Clone repository

```bash
git clone https://github.com/your-username/Laptop-Energy-Monitor.git
```

Truy cập thư mục dự án:

```bash
cd Laptop-Energy-Monitor
```

### 3. Cài đặt thư viện

```bash
pip install psutil matplotlib
```

Các thư viện Tkinter và SQLite3 thường đã được tích hợp sẵn trong Python.

### 4. Khởi chạy ứng dụng

```bash
python main.py
```

Sau khi chạy, cửa sổ Laptop Energy Monitor sẽ xuất hiện với 4 khu vực chức năng chính:

- Giám sát
- Sức khỏe pin
- Lịch sử
- Thống kê

---

## ⚙️ Nguyên lý hoạt động

Ứng dụng được chia thành các module riêng biệt để đảm bảo tính tổ chức và dễ dàng bảo trì.

**1. Thu thập dữ liệu phần cứng**

Module `hardware.py` sử dụng PowerShell để nhận diện CPU, từ đó xác định mức TDP ước tính dựa trên hậu tố của CPU Intel hoặc AMD.

Thông tin sức khỏe pin được lấy từ báo cáo Battery Report của Windows.

**2. Giám sát hệ thống**

Module `main.py` sử dụng `psutil` để lấy thông tin pin, CPU và RAM. Dữ liệu được cập nhật định kỳ và chuyển đến giao diện để hiển thị.

**3. Lưu trữ dữ liệu**

Module `database.py` sử dụng SQLite để lưu lại lịch sử hoạt động, giúp dữ liệu vẫn được giữ lại sau khi đóng ứng dụng.

**4. Trực quan hóa và phân tích**

Module `tabs.py` sử dụng Matplotlib để xây dựng biểu đồ, đồng thời phân tích dữ liệu lịch sử nhằm đưa ra các chỉ số về mức độ hao pin và điện năng tiêu thụ.

## 🧮 Phương pháp ước tính công suất

Dự án sử dụng mức công suất CPU ước tính dựa trên TDP của bộ xử lý.

Công thức:

```python
power = 8 + cpu_percent / 100 * (tdp - 8)
```

Trong đó:

- `power`: Công suất CPU ước tính (W).
- `cpu_percent`: Phần trăm sử dụng CPU.
- `tdp`: Mức công suất tham chiếu được xác định theo dòng CPU.

Các mức TDP tham chiếu được khai báo trong `config.py`.

**Lưu ý:** Đây là phương pháp ước tính phục vụ mục đích theo dõi và phân tích, không phải phép đo công suất điện thực tế của toàn bộ laptop. Công suất thực tế có thể thay đổi theo tải CPU, GPU, màn hình và các linh kiện khác.

## 🎨 Giao diện

Ứng dụng sử dụng tông màu đỏ burgundy kết hợp với các thành phần giao diện dạng card, giúp việc theo dõi thông số trở nên trực quan và dễ quan sát.

## 👨‍💻 Tác giả

**Vũ Trung Kiên – Laptop Energy Monitor**

Được phát triển với mục đích học tập, nghiên cứu và ứng dụng Python vào việc giám sát, phân tích phần cứng máy tính.


