import streamlit as st
from cleaner import clean_content

st.set_page_config(
    page_title="AI Content Cleaner",
    page_icon="🧹",
    layout="wide"
)

st.title("AI Content Cleaner")
st.caption("إزالة الأكواد والتنسيقات فقط بدون إعادة صياغة أو تحسين النص")

input_text = st.text_area(
    "ضع المحتوى هنا",
    height=350,
    placeholder="الصق هنا المحتوى القادم من ChatGPT أو أي محرر آخر..."
)

col1, col2 = st.columns([1, 1])

with col1:
    clean_button = st.button("تنظيف المحتوى", use_container_width=True)

with col2:
    clear_button = st.button("مسح", use_container_width=True)

if clear_button:
    st.rerun()

if clean_button:
    output_text = clean_content(input_text)

    st.subheader("النص بعد التنظيف")
    st.text_area("النتيجة", value=output_text, height=350)

    st.download_button(
        label="تحميل النص TXT",
        data=output_text.encode("utf-8"),
        file_name="cleaned_content.txt",
        mime="text/plain",
        use_container_width=True
    )
