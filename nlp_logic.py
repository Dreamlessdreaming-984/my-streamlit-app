import pandas as pd
import time
import nltk
from pythainlp.tokenize import word_tokenize
import streamlit as st
import re
from typing import Counter
from google import genai
from google.genai import errors
import PyPDF2


def read_txt(file):
    content = file.read().decode("utf-8")
    return content

def detect_text(token):
    thai = bool(re.search(r"[ก-์๐-๙]", token))
    latin = bool(re.search(r"[A-Za-z]", token))
    if thai:
        return "Thai"
    if latin:
        return "English"
    if thai and latin:
        return "Mixed"
    return "Other"

def tokenize_text(text):
    text_detected = detect_text(text)
    if text_detected in ("Thai", "Mixed"):
        return word_tokenize(text, engine="newmm", keep_whitespace=False)
    elif text_detected == "English":
        return nltk.wordpunct_tokenize(text)
    return []

def search_keyword(tokens, find_word, length):
    result = []
    find_word = find_word.lower()
    for i, token in enumerate(tokens):
        if token.lower() == find_word:
            left = " ".join(tokens[max(0,i-length):i])
            right = " ". join(tokens[i+1:i+1+length])
            result.append(f"{left} <<{token}>> {right}")
    return result

def bigram(tokens,  find_word):
    counts = Counter()
    key = [t.lower() for t in tokenize_text(find_word)]
    n = len(key)
    if n == 0:
        return {}
    lowered = [t.lower() for t in tokens]
    for i in range(len(tokens) - n):
        if lowered[i:i + n] == key:
            nxt = tokens[i + n]
            if re.search(r"[ก-์๐-๙A-Za-z0-9]", nxt):
                counts[f"{' '.join(tokens[i:i + n])} {nxt}"] += 1
    return dict(counts.most_common())
@st.cache_resource                     
def get_client():
    return genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

def gemini(file, num_words, retries=3):
    prompt = f"สรุป {file} นี้ด้วยภาษาเดียวกับที่ส่งมา ทั้งหมด {num_words} คำ และส่งกลับมาด้วย ตอบแค่สรุปเท่านั้น ไม่ต้องแสดงความคิดเห็นตัวเองออกมา"
    response = get_client().models.generate_content(model = "gemini-3.5-flash-lite",contents = prompt)
    for attempt in range(retries):
        try:
            response = get_client().models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt,
            )
            return response.text
        except errors.ServerError as e:
            if attempt < retries - 1:
                time.sleep(2 ** attempt)
            else:
                st.error(f"เซิร์ฟเวอร์ Gemini มีปัญหา ({e.code}) กรุณาลองใหม่ภายหลัง")
                st.stop()
    return response.text

def read_pdf(file):
    pdf_reader = PyPDF2.PdfReader(file)
    content = ""
    for page in pdf_reader.pages:
        content += (page.extract_text() or "") + "\n"
    return content

def convert_for_download(df):
    return df.to_csv().encode("utf-8")




