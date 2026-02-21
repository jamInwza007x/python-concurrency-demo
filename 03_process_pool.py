import concurrent.futures
import time
import os

def heavy_computation(number):
    pid = os.getpid()
    print(f"[Process ID: {pid}] กำลังคำนวณงานของเลข {number}...")
    
    result = 0
    for i in range(number * 10_000_000):
        result += i
        
    print(f"[Process ID: {pid}] คำนวณเลข {number} เสร็จแล้ว!")
    return f"เสร็จสมบูรณ์จาก Process {pid}"

def main():
    start_time = time.time()
    
    numbers = [5, 5, 5, 5] 
    
    print("--- เริ่มการประมวลผลแบบ Process Pool ---")
    
    with concurrent.futures.ProcessPoolExecutor() as executor:
        results = list(executor.map(heavy_computation, numbers))
        
    print("สรุปผล:", results)
    print(f"เวลาทำงานทั้งหมด: {time.time() - start_time:.2f} วินาที")

if __name__ == "__main__":
    main()