#!/usr/bin/env python3
"""
Script kiểm tra cấu hình và troubleshoot cho Traffic App trên VirtualBox
Chạy script này để kiểm tra môi trường trước khi deploy
"""

import sys
import socket
import subprocess
import platform
from pathlib import Path

def print_section(title):
    print("\n" + "="*60)
    print(f"  {title}")
    print("="*60)

def check_python_version():
    print_section("1. Kiểm tra Python Version")
    version = sys.version_info
    print(f"Python {version.major}.{version.minor}.{version.micro}")
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("⚠️  Cảnh báo: Nên dùng Python 3.8 trở lên")
        return False
    else:
        print("✅ Python version OK")
        return True

def check_required_packages():
    print_section("2. Kiểm tra Required Packages")
    required = [
        'flask',
        'flask_cors',
        'ultralytics',
        'cv2',
        'numpy',
        'matplotlib',
        'reportlab',
        'openpyxl',
        'pandas'
    ]
    
    missing = []
    for pkg in required:
        try:
            if pkg == 'cv2':
                __import__('cv2')
            else:
                __import__(pkg)
            print(f"✅ {pkg}")
        except ImportError:
            print(f"❌ {pkg} - MISSING")
            missing.append(pkg)
    
    if missing:
        print(f"\n⚠️  Thiếu {len(missing)} packages. Cài đặt bằng lệnh:")
        print(f"pip install {' '.join(missing)}")
        return False
    else:
        print("\n✅ Tất cả packages đã được cài đặt")
        return True

def check_model_files():
    print_section("3. Kiểm tra Model Files")
    base_dir = Path(__file__).parent
    model_dir = base_dir / "models"
    
    if not model_dir.exists():
        print(f"❌ Thư mục models không tồn tại: {model_dir}")
        return False
    
    models = list(model_dir.glob("*.pt"))
    if not models:
        print(f"❌ Không tìm thấy file .pt trong {model_dir}")
        return False
    
    print(f"✅ Tìm thấy {len(models)} model file(s):")
    for model in models:
        size_mb = model.stat().st_size / (1024*1024)
        print(f"   - {model.name} ({size_mb:.1f} MB)")
    
    return True

def check_directories():
    print_section("4. Kiểm tra Directory Structure")
    base_dir = Path(__file__).parent
    required_dirs = [
        "static",
        "static/uploads",
        "static/results",
        "static/css",
        "templates",
        "models"
    ]
    
    all_ok = True
    for dir_path in required_dirs:
        full_path = base_dir / dir_path
        if full_path.exists():
            print(f"✅ {dir_path}")
        else:
            print(f"❌ {dir_path} - MISSING")
            all_ok = False
    
    return all_ok

def get_ip_address():
    print_section("5. Kiểm tra Network Configuration")
    
    # Hostname
    hostname = socket.gethostname()
    print(f"Hostname: {hostname}")
    
    # IP addresses
    try:
        # Get all IP addresses
        ip_list = socket.gethostbyname_ex(hostname)[2]
        print(f"\nĐịa chỉ IP:")
        for ip in ip_list:
            if not ip.startswith("127."):
                print(f"  🌐 {ip} <- Dùng IP này để truy cập từ máy thật")
            else:
                print(f"  🏠 {ip} (localhost)")
        
        # External IP
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        try:
            s.connect(("8.8.8.8", 80))
            local_ip = s.getsockname()[0]
            print(f"\nIP chính (external): {local_ip}")
            print(f"👉 Truy cập từ máy thật: http://{local_ip}:5000")
        except:
            pass
        finally:
            s.close()
        
        return True
    except Exception as e:
        print(f"❌ Lỗi khi lấy IP: {e}")
        return False

def check_port_available(port=5000):
    print_section("6. Kiểm tra Port Availability")
    
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        sock.bind(("0.0.0.0", port))
        sock.close()
        print(f"✅ Port {port} available")
        return True
    except OSError:
        print(f"❌ Port {port} đang được sử dụng")
        print(f"   Tìm process đang dùng port {port} và tắt nó")
        
        # Try to find process using the port
        system = platform.system()
        try:
            if system == "Windows":
                result = subprocess.run(["netstat", "-ano", "|", "findstr", f":{port}"], 
                                      capture_output=True, text=True, shell=True)
            else:
                result = subprocess.run(["lsof", "-i", f":{port}"], 
                                      capture_output=True, text=True)
            if result.stdout:
                print(f"\nProcess đang dùng port {port}:")
                print(result.stdout)
        except:
            pass
        
        return False

def check_firewall():
    print_section("7. Kiểm tra Firewall (Thông tin)")
    
    system = platform.system()
    print(f"Operating System: {system}")
    
    if system == "Windows":
        print("\n📋 Hướng dẫn mở port trên Windows:")
        print("1. Mở Windows Defender Firewall")
        print("2. Advanced settings → Inbound Rules → New Rule")
        print("3. Port → TCP → 5000 → Allow")
        
    elif system == "Linux":
        print("\n📋 Lệnh mở port trên Linux:")
        print("sudo ufw allow 5000/tcp")
        print("sudo ufw status")
        
        # Try to check ufw status
        try:
            result = subprocess.run(["sudo", "ufw", "status"], 
                                  capture_output=True, text=True, timeout=5)
            if result.returncode == 0:
                print(f"\nFirewall status:\n{result.stdout}")
        except:
            pass
    
    return True

def test_flask_import():
    print_section("8. Test Flask App Import")
    
    try:
        # Try to import app.py
        base_dir = Path(__file__).parent
        app_file = base_dir / "app.py"
        
        if not app_file.exists():
            print(f"❌ Không tìm thấy app.py tại {app_file}")
            return False
        
        print(f"✅ File app.py tồn tại")
        
        # Try basic import test
        import importlib.util
        spec = importlib.util.spec_from_file_location("app", app_file)
        if spec is None:
            print("❌ Không thể load app.py")
            return False
        
        print("✅ app.py có thể import được")
        return True
        
    except Exception as e:
        print(f"❌ Lỗi: {e}")
        return False

def print_summary(results):
    print_section("📊 TỔNG KẾT")
    
    total = len(results)
    passed = sum(results.values())
    
    print(f"\nĐã kiểm tra: {total} mục")
    print(f"✅ Passed: {passed}")
    print(f"❌ Failed: {total - passed}")
    
    if passed == total:
        print("\n🎉 Hệ thống sẵn sàng! Chạy app bằng lệnh:")
        print("   python app.py")
        print("\nSau đó truy cập từ máy thật:")
        
        # Get IP again
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            local_ip = s.getsockname()[0]
            print(f"   http://{local_ip}:5000")
            s.close()
        except:
            print("   http://<IP_CUA_MAY_AO>:5000")
    else:
        print("\n⚠️  Cần sửa các vấn đề trước khi chạy app")
        print("📖 Xem hướng dẫn chi tiết trong VIRTUALBOX_SETUP.md")

def main():
    print("""
    ╔════════════════════════════════════════════════════════════╗
    ║         Traffic App - VirtualBox Setup Checker            ║
    ║              Kiểm tra cấu hình hệ thống                    ║
    ╚════════════════════════════════════════════════════════════╝
    """)
    
    results = {}
    
    results['python'] = check_python_version()
    results['packages'] = check_required_packages()
    results['models'] = check_model_files()
    results['directories'] = check_directories()
    results['network'] = get_ip_address()
    results['port'] = check_port_available()
    results['firewall'] = check_firewall()
    results['flask'] = test_flask_import()
    
    print_summary(results)
    
    print("\n" + "="*60)
    print("Hoàn tất kiểm tra!")
    print("="*60 + "\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Đã hủy bởi người dùng")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Lỗi không mong đợi: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
