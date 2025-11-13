# ❓ Vấn đề: Video không chạy khi truy cập từ máy thật

## 🔴 Hiện tượng
Khi triển khai ứng dụng Flask lên máy ảo VirtualBox:
- ✅ Truy cập được giao diện web từ máy thật
- ❌ Video detection không phát/không load được
- ❌ Browser console hiển thị lỗi CORS hoặc Failed to load resource

## 🔍 Nguyên nhân

### 1. **CORS (Cross-Origin Resource Sharing)**
- Browser chặn truy cập tài nguyên (video, images) từ domain khác
- Flask mặc định không cho phép CORS
- Video file từ `static/results/` bị block

### 2. **Network Configuration**
- VirtualBox mặc định dùng NAT → máy ảo có IP riêng
- Máy thật không thể truy cập trực tiếp tài nguyên static

### 3. **Firewall**
- Firewall trên máy ảo có thể chặn kết nối từ bên ngoài
- Port 5000 cần được mở

## ✅ Giải pháp đã áp dụng

### 1. Thêm CORS Support
**File:** `app.py`

```python
from flask_cors import CORS

# Enable CORS cho static files và API
CORS(app, resources={
    r"/static/*": {"origins": "*"},
    r"/api/*": {"origins": "*"}
})
```

**Giải thích:**
- Cho phép browser load video/images từ bất kỳ domain nào
- Áp dụng cho `/static/*` (video files) và `/api/*` (detection API)

### 2. Cài đặt thư viện flask-cors
**File:** `requirements.txt`

```
flask-cors
```

**Cách cài:**
```bash
pip install flask-cors
```

### 3. Đảm bảo Flask binding đúng
**File:** `app.py` (dòng cuối)

```python
app.run(host="0.0.0.0", port=5000, debug=True, threaded=True)
```

**Giải thích:**
- `host="0.0.0.0"` → cho phép truy cập từ tất cả network interfaces
- `port=5000` → port cố định
- `threaded=True` → xử lý nhiều request đồng thời

## 📋 Checklist triển khai

### Trên máy ảo (VirtualBox):

- [x] **Bước 1:** Cài đặt flask-cors
  ```bash
  pip install flask-cors
  ```

- [x] **Bước 2:** Update code (đã sửa tự động)
  - `app.py` đã có CORS config
  - `requirements.txt` đã có flask-cors

- [ ] **Bước 3:** Cấu hình VirtualBox Network
  
  **Option A - Bridged Adapter (Khuyến nghị):**
  1. Tắt máy ảo
  2. Settings → Network → Adapter 1
  3. Attached to: `Bridged Adapter`
  4. Name: Chọn card mạng của máy thật
  5. Khởi động máy ảo
  
  **Option B - NAT + Port Forwarding:**
  1. Tắt máy ảo
  2. Settings → Network → Adapter 1
  3. Attached to: `NAT`
  4. Advanced → Port Forwarding
  5. Thêm rule: Host Port 5000 → Guest Port 5000
  6. Khởi động máy ảo

- [ ] **Bước 4:** Mở firewall port 5000
  
  **Linux/Ubuntu:**
  ```bash
  sudo ufw allow 5000/tcp
  sudo ufw status
  ```
  
  **Windows:**
  - Windows Defender Firewall → Advanced Settings
  - Inbound Rules → New Rule → Port → TCP 5000 → Allow

- [ ] **Bước 5:** Kiểm tra IP của máy ảo
  
  **Linux:**
  ```bash
  ip addr show
  # hoặc
  hostname -I
  ```
  
  **Windows:**
  ```cmd
  ipconfig
  ```
  
  Ghi nhớ IP (ví dụ: `192.168.1.100`)

- [ ] **Bước 6:** Chạy app
  ```bash
  python app.py
  ```
  
  Đợi thấy:
  ```
  * Running on http://0.0.0.0:5000
  ```

- [ ] **Bước 7:** Test từ máy thật
  
  Mở browser trên máy thật, truy cập:
  ```
  http://<IP_MAY_AO>:5000
  ```
  
  Ví dụ: `http://192.168.1.100:5000`

- [ ] **Bước 8:** Test video playback
  1. Upload video hoặc dùng camera
  2. Chạy detection
  3. Kiểm tra video có phát được không
  4. Mở F12 → Console, kiểm tra không có lỗi CORS

## 🔧 Quick Setup Scripts

Để tự động kiểm tra và setup:

### Windows (máy ảo):
```cmd
setup_virtualbox.bat
```

### Linux/Mac (máy ảo):
```bash
chmod +x setup_virtualbox.sh
./setup_virtualbox.sh
```

### Kiểm tra cấu hình:
```bash
python check_setup.py
```

## 🐛 Troubleshooting

### Video vẫn không chạy sau khi cài CORS?

**1. Kiểm tra CORS headers:**
- Mở F12 → Network tab
- Reload trang và load video
- Click vào video request
- Xem Response Headers có `Access-Control-Allow-Origin: *` không

**2. Kiểm tra path của video:**
- F12 → Console tab
- Xem có lỗi 404 (Not Found) không
- Video file phải tồn tại trong `static/results/`

**3. Kiểm tra video codec:**
- Browser chỉ hỗ trợ H.264 codec
- Video từ YOLO đã được encode đúng

**4. Test kết nối:**
```bash
# Từ máy thật, test ping
ping <IP_MAY_AO>

# Test port 5000
# Windows PowerShell:
Test-NetConnection -ComputerName <IP_MAY_AO> -Port 5000

# Linux/Mac:
telnet <IP_MAY_AO> 5000
```

### Browser console errors:

**Error:** `CORS policy: No 'Access-Control-Allow-Origin'`
**Fix:** Đảm bảo đã cài flask-cors và restart app

**Error:** `Failed to load resource: net::ERR_CONNECTION_REFUSED`
**Fix:** Kiểm tra firewall và network configuration

**Error:** `Mixed Content` (HTTP/HTTPS)
**Fix:** Truy cập qua `http://` chứ không phải `https://`

## 📚 Tài liệu tham khảo

- **Chi tiết đầy đủ:** [VIRTUALBOX_SETUP.md](VIRTUALBOX_SETUP.md)
- **General guide:** [README.md](README.md)
- **Check system:** Run `python check_setup.py`

## 🎯 Kết quả mong đợi

Sau khi hoàn tất:
- ✅ Truy cập được giao diện từ máy thật: `http://<IP_MAY_AO>:5000`
- ✅ Upload được file và xem kết quả
- ✅ Video detection phát mượt mà
- ✅ Camera real-time hoạt động
- ✅ Export PDF/Excel được
- ✅ Không còn lỗi CORS trong console

---

**Cần hỗ trợ thêm?** Xem file [VIRTUALBOX_SETUP.md](VIRTUALBOX_SETUP.md) để có hướng dẫn chi tiết hơn!
