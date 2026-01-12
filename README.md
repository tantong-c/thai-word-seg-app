# 📝 Thai Word Segmenter (Batch Process)
# โปรแกรมตัดคำภาษาไทยแบบ Batch

A web-based application built with **Streamlit** for batch processing Thai word segmentation. It utilizes the **PyThaiNLP** library to tokenize multiple `.txt` files simultaneously and provides the output as a downloadable ZIP file.

โปรแกรมเว็บบน Streamlit สำหรับการตัดคำภาษาไทยทีละหลายไฟล์ (Batch processing) โดยใช้ไลบรารี **PyThaiNLP** รองรับการอัปโหลดไฟล์ `.txt` จำนวนมาก และดาวน์โหลดผลลัพธ์ที่ตัดคำแล้วกลับมาเป็นไฟล์ ZIP ได้ทันที

## ✨ Features (คุณสมบัติเด่น)

* **Batch Processing:** Upload and process multiple `.txt` files at once.
    * *รองรับการทำงานพร้อมกันหลายไฟล์*
* **Engine Selection:** Choose between different tokenization engines provided by PyThaiNLP (`newmm`, `longest`, `multi_cut`).
    * *เลือกอัลกอริทึมในการตัดคำได้ (newmm, longest, multi_cut)*
* **Custom Separator:** Define your own token separator (default is `|`).
    * *กำหนดตัวคั่นคำได้เอง (ค่าเริ่มต้นคือ `|`)*
* **Encoding Support:** Handles `UTF-8-SIG` to support text files created on Windows without BOM issues.
    * *รองรับไฟล์จาก Windows (UTF-8-SIG) หมดปัญหาเรื่องสระลอยหรือตัวอักษรเพี้ยน*
* **Eye-Friendly UI:** Customized "Soft Light" theme (Off-white background) to reduce eye strain.
    * *UI แบบถนอมสายตา ปรับสีพื้นหลังเป็นสีเทาอ่อนจางๆ ไม่ขาวจ้า*
* **ZIP Export:** Automatically zips all processed files for a single download.
    * *บีบอัดไฟล์ผลลัพธ์เป็น ZIP ให้อัตโนมัติ ง่ายต่อการดาวน์โหลด*

## 🛠 Installation (การติดตั้ง)

1. **Clone or download this repository** / ดาวน์โหลดโค้ด
2. **Install the required libraries** / ติดตั้งไลบรารีที่จำเป็น:

   ```bash
   pip install streamlit pythainlp