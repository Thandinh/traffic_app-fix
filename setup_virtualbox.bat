@echo off
REM Quick setup script for Traffic App on VirtualBox
REM Run this on the Virtual Machine

echo =========================================================
echo   Traffic App - VirtualBox Quick Setup
echo =========================================================
echo.

echo [1/5] Checking Python installation...
python --version
if %errorlevel% neq 0 (
    echo ERROR: Python not found! Please install Python 3.8+
    pause
    exit /b 1
)
echo OK - Python found
echo.

echo [2/5] Installing required packages...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ERROR: Failed to install packages
    pause
    exit /b 1
)
echo OK - Packages installed
echo.

echo [3/5] Checking system configuration...
python check_setup.py
echo.

echo [4/5] Getting network information...
echo Your IP addresses:
ipconfig | findstr /i "IPv4"
echo.

echo [5/5] Setup complete!
echo.
echo =========================================================
echo   INSTRUCTIONS TO ACCESS FROM HOST MACHINE
echo =========================================================
echo.
echo 1. Make sure VirtualBox network is configured:
echo    - Use Bridged Adapter OR
echo    - Use NAT with Port Forwarding (port 5000)
echo.
echo 2. Open firewall for port 5000 (if needed)
echo.
echo 3. Start the app:
echo    python app.py
echo.
echo 4. From your host machine, open browser and go to:
echo    http://^<VM_IP_ADDRESS^>:5000
echo.
echo For detailed guide, see: VIRTUALBOX_SETUP.md
echo.
echo =========================================================

pause
