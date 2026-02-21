import concurrent.futures
import time
import threading

def download_file(file_name, delay):
    worker_name = threading.current_thread().name
    print(f"[{worker_name}] กำลังโหลด {file_name}...")
    
    time.sleep(delay) 
    
    print(f"[{worker_name}] โหลด {file_name} เสร็จแล้ว! (ใช้เวลา {delay} วินาที)")
    return f"เนื้อหาของ {file_name}"

def main():
    start_time = time.time()
    
    files_to_download = [
        ("ไฟล์ A", 2), 
        ("ไฟล์ B", 3), 
        ("ไฟล์ C", 1),
        ("ไฟล์ D", 2)
    ]
    
    print("--- เริ่มการดาวน์โหลด ---")
    
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as executor:
        futures = [executor.submit(download_file, f[0], f[1]) for f in files_to_download]
        
        for future in concurrent.futures.as_completed(futures):
            print(">> ระบบได้รับ:", future.result())

    print(f"เวลาทำงานทั้งหมด: {time.time() - start_time:.2f} วินาที")

if __name__ == "__main__":
    main()