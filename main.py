import sys
import platform
import os

print("=== Python Environment Setup ===")
print("Hello from Python!")
print("Python Version :", sys.version.split()[0])
print("OS             :", platform.system(), platform.release())
print("Current Folder :", os.getcwd())
print("Status         : Setup Completed")
