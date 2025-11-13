# 🚗 AI Traffic Analysis System

Hệ thống phân tích giao thông thông minh sử dụng YOLO AI với giao diện web hiện đại, hỗ trợ phát hiện xe real-time từ camera, upload ảnh/video, và xuất báo cáo PDF/Excel.

![Traffic Analysis](https://img.shields.io/badge/AI-YOLO-brightgreen) ![Framework](https://img.shields.io/badge/Framework-Flask-blue) ![Python](https://img.shields.io/badge/Python-3.8+-yellow)

## ✨ Tính năng chính

### 🎯 Phát hiện phương tiện
- ✅ **Upload ảnh/video** - Hỗ trợ nhiều định dạng (jpg, png, mp4, avi, mov...)
- ✅ **Real-time camera** - Phát hiện trực tiếp từ webcam với 2 chế độ:
  - 📸 **Snapshot Mode**: Chụp ảnh và phân tích
  - 🎥 **Real-time Mode**: Phát hiện liên tục với FPS tracking
- ✅ **Đếm chính xác** - Đếm số lượng từng loại xe (car, truck, bus, motorcycle...)
- ✅ **Traffic density** - Tính toán mật độ giao thông (%)

### 📊 Phân tích & Báo cáo
- 📈 **Biểu đồ thống kê** - Charts trực quan cho từng loại xe
- 📄 **Export PDF** - Xuất báo cáo chuyên nghiệp với ảnh, biểu đồ, bảng thống kê
- 📗 **Export Excel** - Xuất dữ liệu dạng bảng cho phân tích sâu
- 📜 **Detection History** - Lưu lịch sử các lần phát hiện
- 📉 **Traffic Chart** - Biểu đồ xu hướng giao thông theo thời gian

### ⚙️ Cài đặt nâng cao
- 🎚️ **Confidence Threshold** - Điều chỉnh độ chính xác phát hiện (0.1 - 0.9)
- 🔧 **IOU Threshold** - Điều chỉnh overlap detection (0.1 - 0.9)
- 📏 **Max Detections** - Giới hạn số lượng phát hiện tối đa (50 - 500)
- ⚠️ **Alert Threshold** - Cảnh báo khi mật độ vượt ngưỡng (10% - 100%)

### 🎨 Giao diện hiện đại
- 🌈 **Modern UI** - Gradient design, animations, shadows
- 📱 **Responsive** - Tối ưu cho mobile, tablet, desktop
- 🌙 **Dark mode support** - Tự động theo system preference
- ⚡ **Fast & smooth** - Animations mượt mà, UX tốt

## 📋 Yêu cầu hệ thống

- **Python**: 3.8 hoặc cao hơn
- **RAM**: Tối thiểu 4GB (khuyến nghị 8GB)
- **GPU**: Không bắt buộc (có GPU NVIDIA sẽ nhanh hơn)
- **Webcam**: Cần thiết nếu sử dụng tính năng camera

## 🚀 Cài đặt

### 1. Clone hoặc download project

```bash
git clone <repository-url>
cd traffic_app_test1
```

### 2. Tạo virtual environment (khuyến nghị)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Cài đặt dependencies

```bash
pip install -r requirements.txt
```

**Các thư viện chính:**
- `flask` - Web framework
- `ultralytics` - YOLO model
- `opencv-python-headless` - Image/video processing
- `matplotlib` - Charts
- `reportlab` - PDF export
- `openpyxl` - Excel export
- `pandas` - Data processing

### 4. Đặt YOLO model

Đặt file model `.pt` vào thư mục `models/`:

```
traffic_app_test1/
├── models/
│   └── fixed_vehicle_model.pt  ← Model của bạn
├── app.py
└── ...
```

**Lưu ý:** Nếu tên model khác, sửa trong `app.py`:

```python
MODEL_FILENAME = "your_model_name.pt"
```

### 5. Chạy ứng dụng

```bash
python app.py
```

Server sẽ chạy tại: **http://localhost:5000**

### 6. 🖥️ Triển khai lên VirtualBox (Truy cập từ máy thật)

**Nếu bạn muốn chạy app trên máy ảo VirtualBox và truy cập từ máy thật:**

1. **Cài đặt flask-cors** (đã được thêm vào requirements.txt):
   ```bash
   pip install flask-cors
   ```

2. **Kiểm tra cấu hình** bằng script helper:
   ```bash
   python check_setup.py
   ```

3. **Cấu hình VirtualBox Network**:
   - Dùng **Bridged Adapter** (khuyến nghị) hoặc
   - Dùng **NAT + Port Forwarding** (port 5000)
   
4. **Mở firewall** cho port 5000 trên máy ảo

5. **Chạy app** và truy cập từ máy thật: `http://<IP_MAY_AO>:5000`

📖 **Xem hướng dẫn chi tiết**: [VIRTUALBOX_SETUP.md](VIRTUALBOX_SETUP.md)

## 📖 Hướng dẫn sử dụng

### 🖼️ Upload & Phân tích ảnh/video

1. Vào trang chủ: http://localhost:5000
2. Click **"Choose File"** và chọn ảnh hoặc video
3. Click **"Run Detection"**
4. Xem kết quả ở cột **Result** (bên phải):
   - Ảnh/video đã được đánh dấu
   - Bảng thống kê số lượng xe
   - Biểu đồ phân loại
   - Traffic density

### 📸 Camera Snapshot Mode

1. Click tab **"Camera"**
2. Chọn **"📸 Snapshot Mode"**
3. Click **"📷 Open Camera"** → cho phép truy cập camera
4. Click **"📸 Take Snapshot"** để chụp và phân tích
5. Kết quả hiển thị tại cột **Result**

### 🎥 Camera Real-time Mode

1. Click tab **"Camera"**
2. Chọn **"🎥 Real-time Mode"**
3. Click **"📷 Open Camera"**
4. Click **"▶️ Start Detection"**
5. Xem video phát hiện real-time tại cột **Result**
6. Theo dõi FPS, số xe, mật độ tại tab Camera
7. Click **"⏸️ Stop Detection"** để dừng

### ⚙️ Cài đặt Detection Parameters

1. Click tab **"⚙️ Settings"**
2. Điều chỉnh các thanh trượt:
   - **Confidence**: Độ chính xác (thấp = nhiều detection, cao = chặt chẽ hơn)
   - **IOU**: Overlap threshold (xử lý trùng lặp)
   - **Max Detections**: Số lượng tối đa mỗi frame
   - **Alert Threshold**: Ngưỡng cảnh báo mật độ cao
3. Click **"💾 Save Settings"**
4. Cài đặt áp dụng cho tất cả detection sau đó

### 📄 Export báo cáo

Sau khi có kết quả detection:

1. **Export PDF**:
   - Click **"📄 Export PDF"**
   - File PDF sẽ tự động download
   - Báo cáo bao gồm: Metadata, bảng thống kê, biểu đồ, ảnh kết quả

2. **Export Excel**:
   - Click **"📗 Export Excel"**
   - File Excel sẽ tự động download
   - Dữ liệu dạng bảng, dễ phân tích trong Excel

### 📜 Xem lịch sử

1. Click tab **"📜 History"**
2. Xem danh sách các lần phát hiện:
   - Thời gian
   - Loại (image/video/camera)
   - Số lượng xe
   - Traffic density
3. Click **"🗑️ Clear"** để xóa lịch sử

## 🔧 API Endpoints

### 1. Upload Detection
```bash
POST /api/detect
Content-Type: multipart/form-data

# Example with curl
curl -F "file=@test.jpg" http://localhost:5000/api/detect
```

**Response:**
```json
{
  "status": "ok",
  "result_path": "results/image_xxx/test.jpg",
  "chart": "results/image_xxx/chart.png",
  "counts": {"car": 5, "truck": 2},
  "density": 14.0,
  "total": 7
}
```

### 2. Frame Detection (Base64)
```bash
POST /api/detect_frame
Content-Type: application/json

{
  "image": "data:image/jpeg;base64,/9j/4AAQSkZJRg..."
}
```

### 3. Real-time Detection
```bash
POST /api/detect_realtime
Content-Type: application/json

{
  "image": "data:image/jpeg;base64,..."
}
```

**Response:**
```json
{
  "status": "ok",
  "annotated": "data:image/jpeg;base64,...",
  "counts": {"car": 3, "motorcycle": 1},
  "density": 8.0,
  "total": 4,
  "alert": false
}
```

### 4. Settings Management
```bash
# Get current settings
GET /api/settings

# Update settings
POST /api/settings
Content-Type: application/json

{
  "confidence": 0.3,
  "iou": 0.5,
  "max_det": 300,
  "alert_threshold": 75
}
```

### 5. History
```bash
# Get history
GET /api/history

# Clear history
POST /api/history/clear
```

### 6. Export
```bash
# Export PDF
POST /api/export/pdf
Content-Type: application/json

{
  "image_path": "results/...",
  "chart_path": "results/.../chart.png",
  "counts": {...},
  "density": 20,
  "total": 10,
  "source_type": "image"
}

# Export Excel
POST /api/export/excel
# Same body as PDF
```

## 🎨 Cấu trúc thư mục

```
traffic_app_test1/
├── app.py                      # Flask application chính
├── requirements.txt            # Python dependencies
├── README.md                   # File này
├── models/                     # YOLO models
│   └── fixed_vehicle_model.pt
├── static/                     # Static files
│   ├── css/
│   │   └── style.css          # Modern CSS styling
│   ├── uploads/               # Uploaded files
│   └── results/               # Detection results
│       ├── image_xxx/
│       ├── video_xxx/
│       └── cam_xxx/
└── templates/                  # HTML templates
    └── index.html             # Main UI
```

## ⚡ Tối ưu hiệu suất

### GPU Acceleration (NVIDIA)

Nếu có GPU NVIDIA, cài đặt CUDA để tăng tốc:

```bash
# Cài đặt PyTorch với CUDA support
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

YOLO sẽ tự động sử dụng GPU nếu có.

### Giảm lag real-time

Trong `index.html`, điều chỉnh interval:

```javascript
// Tăng interval (ms) nếu lag
realtimeInterval = setInterval(processRealtimeFrame, 200); // 200ms = ~5 FPS
```

### Tối ưu video

Giảm FPS khi xử lý video lớn trong `app.py`:

```python
# Process every N frames
if frame_count % 2 == 0:  # Skip 1 frame
    continue
```

## 🐛 Troubleshooting

### ❌ "Model not found"
- Kiểm tra file model có trong `models/`
- Đảm bảo tên file khớp với `MODEL_FILENAME` trong `app.py`

### ❌ Camera không hoạt động
- Cho phép truy cập camera trong browser
- Thử browser khác (Chrome/Edge hoạt động tốt nhất)
- Chỉ hoạt động trên HTTPS hoặc localhost

### ❌ Video không phát
- Đảm bảo browser hỗ trợ H.264 codec
- Thử browser khác hoặc cập nhật browser

### ❌ Lỗi import reportlab/openpyxl
```bash
pip install --upgrade reportlab openpyxl pandas
```

### ❌ Server chậm
- Giảm `max_det` trong Settings
- Tăng `confidence` để lọc ít object hơn
- Sử dụng GPU nếu có

## 📝 Ghi chú

- **Development server**: Flask development server chỉ dùng cho testing
- **Production**: Sử dụng `gunicorn` hoặc `waitress` cho production
- **Security**: Thay đổi `app.secret_key` trong `app.py`
- **Model**: Hệ thống hỗ trợ bất kỳ YOLO model `.pt` nào

## 🔄 Updates & Roadmap

### ✅ Hoàn thành
- [x] Modern UI với CSS gradient & animations
- [x] Real-time camera detection
- [x] PDF/Excel export
- [x] Settings panel
- [x] Detection history
- [x] Alert system
- [x] Responsive design

### 🚧 Đang phát triển
- [ ] Video recording từ real-time detection
- [ ] Multi-camera support
- [ ] Advanced analytics dashboard
- [ ] Email/SMS notifications
- [ ] User authentication

## 👨‍💻 Tác giả

AI Traffic Analysis System - Phát triển bởi AI Assistant

## 📄 License

MIT License - Tự do sử dụng cho mục đích học tập và thương mại.

---

**Cần hỗ trợ?** 
- Kiểm tra phần Troubleshooting
- Xem logs trong terminal khi chạy `python app.py`
- Kiểm tra browser console (F12) cho lỗi JavaScript

**Chúc bạn phân tích giao thông vui vẻ! 🚗🚙🚌🏍️**
