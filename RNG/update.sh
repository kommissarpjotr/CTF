#!/bin/bash

# Update package lists
echo "[+] Updating package lists..."
sudo apt update -y

# Upgrade installed packages
echo "[+] Upgrading installed packages..."
sudo apt upgrade -y

# Optionally, upgrade distribution packages
echo "[+] Running full-upgrade (optional)..."
sudo apt full-upgrade -y

# Remove unnecessary packages
echo "[+] Removing unnecessary packages..."
sudo apt autoremove -y

# Clean up
echo "[+] Cleaning up package cache..."
sudo apt clean

clear

apt list --upgradable

echo "[✔] System update and upgrade complete!"
