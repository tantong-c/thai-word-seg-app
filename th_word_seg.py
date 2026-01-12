import streamlit as st
import os
from pythainlp import word_tokenize
import io
import zipfile

# --- UI Setup ---
st.set_page_config(page_title="Thai Word Segmenter", page_icon="✂️")

# --- 🎨 1. ปรับ Theme เป็นสีสว่างแบบถนอมสายตา (Soft Light) ---
st.markdown("""
<style>
    /* พื้นหลังหลักสีเทาอ่อนจางๆ (Off-white) ไม่ขาวจ้า */
    .stApp {
        background-color: #E8E8E8;
        color: #212529;
    }
    /* ปรับ Sidebar ให้สีเข้มกว่าพื้นหลังนิดนึง */
    [data-testid="stSidebar"] {
        background-color: #E9ECEF;
    }
    /* ปรับหัวตารางให้เด่นขึ้นแต่ไม่แสบตา */
    th {
        background-color: #DEE2E6 !important;
        color: #212529 !important;
    }
</style>
""", unsafe_allow_html=True)

st.title("✂️ โปรแกรมตัดคำภาษาไทย (Batch Process) -- Thai Word Segmenter")
st.write("อัปโหลดไฟล์ .txt หลายๆ ไฟล์ เพื่อตัดคำด้วย `pythainlp` และดาวน์โหลดผลลัพธ์เป็นไฟล์ Zip")
st.write("Upload multiple .txt files to perform word segmentation using `pythainlp` and download the results as a Zip file.")

# --- Sidebar Settings ---

st.sidebar.header("การตั้งค่าการตัดคำ -- Setting")

engine = st.sidebar.selectbox(
    "Select Engine", ["newmm", "longest", "multi_cut"])
separator = st.sidebar.text_input("ตัวคั่นคำ (Separator)", value="|")

st.sidebar.link_button(
    "Mini AntConc App", "https://mini-antconc-all-in-one-app-ufyxpd5sstrptfvl7koufd.streamlit.app/")

# --- File Uploader ---
uploaded_files = st.file_uploader(
    "เลือกไฟล์ข้อความ (.txt) -- Select file(s)", type="txt", accept_multiple_files=True)

if uploaded_files:
    st.info(f"เลือกไฟล์ทั้งหมด {len(uploaded_files)} ไฟล์")

    if st.button("เริ่มตัดคำทั้งหมด"):
        # สร้าง Buffer สำหรับเก็บไฟล์ Zip ในหน่วยความจำ
        zip_buffer = io.BytesIO()

        with zipfile.ZipFile(zip_buffer, "a", zipfile.ZIP_DEFLATED, False) as zip_file:
            progress_bar = st.progress(0)

            for i, uploaded_file in enumerate(uploaded_files):
                try:
                    # 1. อ่านเนื้อหาจากไฟล์ที่อัปโหลด
                    # ใช้ decode('utf-8-sig') เพื่อรองรับไฟล์จาก Windows
                    content = uploaded_file.read().decode("utf-8-sig")

                    # 2. ตัดคำ
                    tokens = word_tokenize(
                        content, engine=engine, keep_whitespace=True)
                    segmented_text = separator.join(tokens)

                    # 3. เตรียมชื่อไฟล์ใหม่
                    name_part, extension = os.path.splitext(uploaded_file.name)
                    new_filename = f"{name_part}_seg{extension}"

                    # 4. เขียนไฟล์ลงใน Zip (ในหน่วยความจำ)
                    zip_file.writestr(new_filename, segmented_text)

                    # อัปเดต Progress
                    progress_bar.progress((i + 1) / len(uploaded_files))

                except Exception as e:
                    st.error(
                        f"เกิดข้อผิดพลาดกับไฟล์ {uploaded_file.name}: {e}")

        # --- Download Button ---
        st.success("ตัดคำเสร็จเรียบร้อยแล้ว!")
        st.download_button(
            label="📥 ดาวน์โหลดผลลัพธ์ทั้งหมด (ZIP)",
            data=zip_buffer.getvalue(),
            file_name="segmented_files.zip",
            mime="application/zip"
        )
