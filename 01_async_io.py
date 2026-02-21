import asyncio
import time

async def fetch_data(api_name, delay):
    print(f"[{api_name}] เริ่มดึงข้อมูล...")
    await asyncio.sleep(delay)
    print(f"[{api_name}] ดึงข้อมูลสำเร็จ! (ใช้เวลา {delay} วินาที)")

async def main():
    start_time = time.time()
    
    tasks = [
        fetch_data("งานที่ 1", 2),
        fetch_data("งานที่ 2", 3),
        fetch_data("งานที่ 3", 1)
    ]
    
    await asyncio.gather(*tasks)
    
    print(f"เวลาทำงานทั้งหมด: {time.time() - start_time:.2f} วินาที")

if __name__ == "__main__":
    asyncio.run(main())