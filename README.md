# 🚀 Fast Port Scanner v1.0 
![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Status](https://img.shields.io/badge/Status-Stable-brightgreen)
![Security](https://img.shields.io/badge/Category-Networking-yellow)

A fast, multi-threaded port scanner written in Python.  
This tool allows users to scan any host, choose a custom port range, and automatically save results to scan_results.txt.

### 🔧 Features  
- User input (no terminal arguments needed)  
- Multi-threaded scanning (very fast)  
- Detects all open ports in the selected range  
- Automatic logging to a timestamped results file  

### 🖥 How to Use  
1. Run the script
2. Enter the host (IP or domain)  
3. Enter the start port  
4. Enter the end port  
5. View results in the terminal + saved in scan_results.txt

### 📁 Output  
Results are appended to a log file like this:
— Scan on 2025-11-09 01:11:22 —
Host: 192.168.1.1
Range: 1–1000
Open ports:
	•	22
	•	443
