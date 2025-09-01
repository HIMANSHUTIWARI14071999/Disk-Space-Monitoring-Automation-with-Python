import shutil
import logging
import schedule

logging.basicConfig(filename="disk_usage.log", level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
def disk_usage():
    disk = shutil.disk_usage("/")
    perused = (disk.total - disk.free)/disk.total*100
    if perused > 25:
        logging.warning(f"Disk usage is above 25%: {perused:.2f}% used")
    elif perused > 95:
        logging.critical(f"Disk usage is above 20%: {perused:.2f}% used")

schedule.every(10).seconds.do(disk_usage)
while True:
    schedule.run_pending() 


