# Python Concurrency & Parallelism Demo

โปรเจกต์ขนาดเล็กสำหรับทดสอบและทำความเข้าใจการทำงานแบบพร้อมๆ กันใน Python

## ไฟล์ในโปรเจกต์
1. `01_async_io.py`: ทดสอบ Asyncio (เหมาะกับ I/O Bound แบบไม่ต้องรอคิว)
2. `02_thread_pool.py`: ทดสอบ Thread Pool (เหมาะกับ I/O Bound เช่น โหลดไฟล์/ดึงข้อมูล)
3. `03_process_pool.py`: ทดสอบ Process Pool (เหมาะกับ CPU Bound ที่ต้องใช้พลังคำนวณหนักๆ)

## วิธีรัน
รันแต่ละไฟล์ผ่าน Terminal ตัวอย่างเช่น:
`python 01_async_io.py`