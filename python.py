import platform
import os
import time
import shutil

try:
    import psutil
except ImportError:
    os.system("pip install psutil")
    import psutil


def system_monitor():
    os.system("cls" if os.name == "nt" else "clear")

    print("=" * 40)
    print("       PYTHON SYSTEM MONITOR")
    print("=" * 40)

    print(f"OS: {platform.system()} {platform.release()}")
    print(f"Architecture: {platform.machine()}")
    print(f"Processor: {platform.processor()}")

    print("-" * 40)

    print(f"CPU Usage: {psutil.cpu_percent(interval=1)}%")

    memory = psutil.virtual_memory()
    print(f"RAM Usage: {memory.percent}%")
    print(f"RAM Used: {memory.used / (1024**3):.2f} GB")
    print(f"RAM Total: {memory.total / (1024**3):.2f} GB")

    disk = shutil.disk_usage("/")
    print(f"Disk Used: {disk.used / (1024**3):.2f} GB")
    print(f"Disk Free: {disk.free / (1024**3):.2f} GB")

    print("-" * 40)
    print("Monitoring completed.")


while True:
    system_monitor()
    time.sleep(3)
