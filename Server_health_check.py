import psutil

cpu_usage=psutil.cpu_percent(interval=1)
memory_usage=psutil.virtual_memory().percent
disk_space=psutil.disk_usage('/').percent


threshold="80"
print(f"CPU usage:{cpu_usage:.2f}%")
print(f"Memory usage:{memory_usage:.2f}%")
print(f"Disk usage:{disk_space:.2f}%")

capture_output=True
text=True

if cpu_usage>=80:
 print("CPU usage has breached the capacity")

if memory_usage>=80:
  print("Memory usage has breached the capacity")

if disk_space>=80:
   print("Disk space has breached the capacity")

if cpu_usage < 80 and memory_usage < 80 and disk_space < 80:
    print("Server Healthy")
 

