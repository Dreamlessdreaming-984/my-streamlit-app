import streamlit as st
import pandas as pd
from nlp_logic import read_txt
from nlp_logic import search_keyword
from nlp_logic import tokenize_text
from nlp_logic import bigram
from nlp_logic import gemini
from nlp_logic import read_pdf
from nlp_logic import convert_for_download
st.markdown(
    "<p style='text-align: right; font-size: 18px;'>จิรัชญา มานะเกษม</p>",
    unsafe_allow_html=True,
)
st.markdown(
    """<div style='text-align: center; font-family: Lora; font-size: 45px;'>
            <p style="font-size: inherit;">Find Your Keyword</p>
            <p style="font-size: inherit;">Bigram Table</p>
            <p style="font-size: inherit;">Summarizing your file!</p>""",
    unsafe_allow_html=True,
)
st.markdown(
    "<p style='font-size: 18px;'>เว็ปไซต์นี้มีวัตถุประสงค์เพื่อตามหาคำในไฟล์ (TXT, PDF) ทำตารางความถี่ของคำใกล้เคียงกัน และสรุปเนื้อหาในไฟล์</p>",
    unsafe_allow_html=True,
)
st.divider()
st.markdown(
    """
    <div style="font-size: 16px;">
        <p style="font-size: 20px;color: #A0361B;"><b>STEPS/วิธีใช้งาน</b></p>
        <ol>
            <li style="font-size: inherit;">Upload your file (TXT or PDF). อัปโหลดไฟล์</li>
            <li style="font-size: inherit;">Choose a function: Search, Bigram Table, or Summary. เลือกฟังก์ชันที่ต้องการใช้งาน</li>
            <li style="font-size: inherit;">Export the results from each function. ดาวน์โหลดไฟล์</li>
        </ol>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown("Available Language:  *English*, *ไทย*")

uploaded_file = st.file_uploader("Upload Your File", type=["txt","pdf"], accept_multiple_files=False, max_upload_size=50, key="file_uploaded")


if uploaded_file is not None:
    file_name = uploaded_file.name.lower()

    if file_name.endswith(".txt"):
        text = read_txt(uploaded_file)
    elif file_name.endswith(".pdf"):
        text = read_pdf(uploaded_file)
    else:
        st.error("Please upload a .txt or .pdf file.")
        st.stop()
    
    if not text or not text.strip():
        st.error("No text could be extracted from this file.")
        st.stop()
    tokens = tokenize_text(text)

    option_maps = {"Search": "Search"
       ,"Bigram Table": "Bigram Table"
       ,"Summary": "Summary"}
    selection = st.segmented_control("Functions", options=list(option_maps.keys()), format_func=lambda option: option_maps[option],selection_mode="single")

    if selection == "Search":
        st.header("Search", divider="yellow")
        find_word = st.text_input("Enter your keyword", type="search")
        length = st.slider("How long do you want the text to be?", min_value=0, max_value=10)
        if st.button("Process"):
            if not find_word:
                st.warning("Please enter a keyword")
            else:
                results = search_keyword(tokens, find_word, length)

                if not results:
                    st.write("No matches found.")
                else:
                    for r in results:
                        st.write(r)

                    st.download_button(
                        label="Download text",
                        data="\n".join(str(r) for r in results),
                        file_name=f"{find_word}.txt",
                        mime="text/plain",
                        on_click="ignore",
                        type="primary",
                        icon=":material/download:",
                    )
                    

    if selection == "Bigram Table":
        st.header("Bigram Table", divider="yellow")
        find_word = st.text_input("Enter your keyword", type="search")
        if st.button("Process"):
            bi = bigram(tokens, find_word)
            df = pd.DataFrame(list(bi.items()), columns=["Bigram", "Count"])
            st.dataframe(df, width="stretch")
            csv = convert_for_download(df)
            st.download_button(
            label="Download CSV",
            data=csv,
            file_name=f"{find_word}.csv",
            mime="text/csv",
            icon=":material/download:",
            on_click="ignore"
            )



    if selection == "Summary":
        st.header("Summary", divider="yellow")
        num_words = st.number_input("Number of words",placeholder="Type a number...", min_value=100, max_value=1000)
        if st.button("Summarize"):
            with st.spinner("Summarizing..."):
                summary = gemini(text, num_words)
                st.write(summary)
                st.download_button(
                label="Download text",
                data=summary,
                file_name= f"File_Summary.txt",
                on_click="ignore",
                type="primary",
                icon=":material/download:"
                )
    st.markdown(f"Your selected options: {selection}")
    


