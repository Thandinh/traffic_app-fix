#!/bin/bash
# Quick setup script for Traffic App on VirtualBox (Linux/Mac)
# Run this on the Virtual Machine

echo "========================================================="
echo "  Traffic App - VirtualBox Quick Setup"
echo "========================================================="
echo ""

echo "[1/5] Checking Python installation..."
python3 --version
if [ $? -ne 0 ]; then
    echo "ERROR: Python not found! Please install Python 3.8+"
    exit 1
fi
echo "OK - Python found"
echo ""

echo "[2/5] Installing required packages..."
pip3 install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install packages"
    exit 1
fi
echo "OK - Packages installed"
echo ""

echo "[3/5] Checking system configuration..."
python3 check_setup.py
echo ""

echo "[4/5] Getting network information..."
echo "Your IP addresses:"
if command -v ip &> /dev/null; then
    ip addr show | grep "inet " | grep -v "127.0.0.1"
elif command -v ifconfig &> /dev/null; then
    ifconfig | grep "inet " | grep -v "127.0.0.1"
else
    hostname -I
fi
echo ""

echo "[5/5] Checking firewall..."
if command -v ufw &> /dev/null; then
    echo "Opening port 5000 in firewall..."
    sudo ufw allow 5000/tcp
    sudo ufw status | grep 5000
else
    echo "UFW not found. Please manually open port 5000 in your firewall."
fi
echo ""

echo "========================================================="
echo "   INSTRUCTIONS TO ACCESS FROM HOST MACHINE"
echo "========================================================="
echo ""
echo "1. Make sure VirtualBox network is configured:"
echo "   - Use Bridged Adapter OR"
echo "   - Use NAT with Port Forwarding (port 5000)"
echo ""
echo "2. Start the app:"
echo "   python3 app.py"
echo ""
echo "3. From your host machine, open browser and go to:"
echo "   http://<VM_IP_ADDRESS>:5000"
echo ""
echo "For detailed guide, see: VIRTUALBOX_SETUP.md"
echo ""
echo "========================================================="
echo ""

read -p "Press Enter to continue..."
