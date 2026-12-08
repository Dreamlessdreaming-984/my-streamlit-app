# Find the word in file, making Bigram Table and Summarizing your file (Streamlit)
เว็ปไซต์นี้มีวัตถุประสงค์เพื่อตามหาคำในไฟล์ (TXT, PDF) ทำตารางความถี่ของคำใกล้เคียงกัน และสรุปเนื้อหาในไฟล์

สามฟังก์ชันในการอ่านไฟล์: หาคำในไฟล์ สร้างตารางจับความถี่ของคำที่ติดกัน และสรุปเนื้อหาในไฟล์

- `nlp_logic.py`: ส่วนประมวลผล (processing): `convert_for_download()`, `read_pdf()`, `gemini()`, `bigram()`, `tokenize_text()`, `search_keyword()` and `read_txt()` 
- `findkeyword.py`: ส่วนหน้าตา (interface), made with Streamlit
- `requirements.txt`: libraries to install

## Run / วิธีรัน

```bash
pip install -r requirements.txt
streamlit run findkeyword.py
```

The app opens at https://my-first-app-llm-findkeyword.streamlit.app/ / แอปจะเปิดที่ https://my-first-app-llm-findkeyword.streamlit.app/
