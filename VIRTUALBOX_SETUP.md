# Hướng dẫn triển khai lên VirtualBox và truy cập từ máy thật

## Vấn đề
Khi triển khai app lên máy ảo VirtualBox, video không chạy được khi truy cập từ máy thật do:
1. **CORS (Cross-Origin Resource Sharing)** - Browser chặn tài nguyên từ domain khác
2. **Network Configuration** - VirtualBox cần cấu hình đúng để máy ngoài truy cập được
3. **Firewall** - Có thể chặn kết nối từ bên ngoài

## Giải pháp đã áp dụng

### 1. Thêm CORS Support (✅ Đã sửa)
Đã thêm `flask-cors` vào `app.py` để cho phép truy cập tài nguyên từ các domain khác:
```python
from flask_cors import CORS

# Enable CORS
CORS(app, resources={
    r"/static/*": {"origins": "*"},
    r"/api/*": {"origins": "*"}
})
```

### 2. Cài đặt thư viện bổ sung
Chạy lệnh sau trên máy ảo:
```bash
pip install flask-cors
```
Hoặc cài đặt toàn bộ:
```bash
pip install -r requirements.txt
```

## Cấu hình VirtualBox

### Bước 1: Cấu hình Network Adapter
Có 2 cách cấu hình network:

#### **Cách 1: Bridged Adapter (Khuyến nghị)**
1. Tắt máy ảo
2. Vào **Settings → Network → Adapter 1**
3. Chọn **Attached to**: `Bridged Adapter`
4. Chọn **Name**: Card mạng của máy thật (WiFi hoặc Ethernet)
5. Khởi động lại máy ảo

**Lợi ích**: Máy ảo có IP riêng trên cùng mạng với máy thật, dễ truy cập.

#### **Cách 2: Port Forwarding với NAT**
1. Tắt máy ảo
2. Vào **Settings → Network → Adapter 1**
3. Chọn **Attached to**: `NAT`
4. Nhấn **Advanced → Port Forwarding**
5. Thêm rule mới:
   - **Name**: Flask
   - **Protocol**: TCP
   - **Host IP**: (để trống hoặc 0.0.0.0)
   - **Host Port**: 5000
   - **Guest IP**: (để trống)
   - **Guest Port**: 5000
6. Nhấn OK và khởi động máy ảo

### Bước 2: Kiểm tra IP của máy ảo
**Trên Linux/Ubuntu:**
```bash
ip addr show
# hoặc
ifconfig
```

**Trên Windows trong máy ảo:**
```cmd
ipconfig
```

Ghi nhớ địa chỉ IP (ví dụ: `192.168.1.100`)

### Bước 3: Cấu hình Firewall trên máy ảo

**Ubuntu/Linux:**
```bash
# Cho phép port 5000
sudo ufw allow 5000/tcp

# Kiểm tra status
sudo ufw status
```

**Windows trong máy ảo:**
1. Mở **Windows Defender Firewall**
2. Click **Advanced settings**
3. Click **Inbound Rules → New Rule**
4. Chọn **Port → TCP → Specific local ports: 5000**
5. Chọn **Allow the connection**
6. Áp dụng cho tất cả profiles
7. Đặt tên: "Flask App Port 5000"

### Bước 4: Chạy ứng dụng
```bash
cd /path/to/traffic_app
python app.py
```

Ứng dụng sẽ chạy trên `http://0.0.0.0:5000` (đã được cấu hình sẵn trong code)

### Bước 5: Truy cập từ máy thật

**Nếu dùng Bridged Adapter:**
```
http://<IP_CUA_MAY_AO>:5000
```
Ví dụ: `http://192.168.1.100:5000`

**Nếu dùng NAT với Port Forwarding:**
```
http://localhost:5000
```
hoặc
```
http://127.0.0.1:5000
```

## Kiểm tra và Debug

### 1. Kiểm tra kết nối
Từ máy thật, ping máy ảo:
```bash
ping <IP_CUA_MAY_AO>
```

### 2. Kiểm tra port có mở không
Từ máy thật:
```bash
# Windows
Test-NetConnection -ComputerName <IP_MAY_AO> -Port 5000

# Linux/Mac
telnet <IP_MAY_AO> 5000
# hoặc
nc -zv <IP_MAY_AO> 5000
```

### 3. Kiểm tra Flask có chạy đúng không
Trên máy ảo:
```bash
# Kiểm tra process
ps aux | grep python
# hoặc trên Windows
tasklist | findstr python

# Kiểm tra port
netstat -tuln | grep 5000
# hoặc trên Windows
netstat -an | findstr 5000
```

### 4. Kiểm tra logs
Xem console output của Flask để debug lỗi:
```
 * Running on http://0.0.0.0:5000
 * Debugger is active!
```

## Xử lý lỗi thường gặp

### ❌ Video không load/phát được
**Nguyên nhân**: CORS hoặc đường dẫn sai
**Giải pháp**: 
- Đã thêm `flask-cors` ✅
- Kiểm tra Console của browser (F12) xem có lỗi CORS không
- Đảm bảo video file tồn tại trong thư mục `static/results/`

### ❌ Không kết nối được từ máy thật
**Nguyên nhân**: Network hoặc firewall
**Giải pháp**:
1. Kiểm tra network mode (dùng Bridged Adapter)
2. Tắt firewall tạm thời để test:
   ```bash
   # Ubuntu
   sudo ufw disable
   
   # Windows
   # Vào Control Panel → Windows Defender Firewall → Turn off
   ```
3. Ping để kiểm tra kết nối

### ❌ ERR_CONNECTION_REFUSED
**Nguyên nhân**: Flask chưa chạy hoặc chạy sai port
**Giải pháp**:
- Đảm bảo Flask đang chạy: `python app.py`
- Kiểm tra app.py có dòng: `app.run(host="0.0.0.0", port=5000)` ✅
- Kiểm tra không có app nào khác dùng port 5000

### ❌ Mixed Content Error (HTTP/HTTPS)
**Nguyên nhân**: Truy cập qua HTTPS nhưng tài nguyên là HTTP
**Giải pháp**:
- Truy cập qua HTTP: `http://` (không phải `https://`)
- Hoặc cài đặt SSL certificate cho Flask

## Performance Tips

### 1. Tăng tốc độ xử lý video
Trong `app.py`, điều chỉnh:
```python
DETECTION_SETTINGS = {
    "confidence": 0.25,  # Tăng lên 0.3-0.4 để giảm false positive
    "iou": 0.45,
    "max_det": 300,
    "alert_threshold": 70
}
```

### 2. Giảm kích thước video output
Sửa phần encode video để giảm bitrate:
```python
fourcc = cv2.VideoWriter_fourcc(*"mp4v")
# Thêm parameters để giảm bitrate nếu cần
```

### 3. Tăng RAM cho máy ảo
1. Tắt máy ảo
2. Settings → System → Base Memory
3. Tăng lên ít nhất 4GB (4096 MB) nếu có thể
4. Settings → System → Processor
5. Tăng CPU cores lên 2-4 cores

## Checklist triển khai

- [ ] Cài đặt `flask-cors`: `pip install flask-cors`
- [ ] Cấu hình VirtualBox network (Bridged Adapter hoặc NAT + Port Forwarding)
- [ ] Mở port 5000 trên firewall máy ảo
- [ ] Kiểm tra IP của máy ảo
- [ ] Chạy app: `python app.py`
- [ ] Test ping từ máy thật tới máy ảo
- [ ] Test truy cập `http://<IP_MAY_AO>:5000`
- [ ] Upload file và kiểm tra video có chạy không

## Liên hệ và Support
Nếu vẫn gặp vấn đề, vui lòng:
1. Chụp ảnh màn hình lỗi
2. Chụp console log của Flask
3. Chụp Console log của browser (F12)
4. Gửi thông tin cấu hình network của VirtualBox
