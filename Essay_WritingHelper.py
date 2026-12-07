import streamlit as st
from pypdf import PdfReader

def word_count(text):
    return len(text.split())

def sentence_count(text):
    return text.count('.') + text.count('?') + text.count('!')

def character_count(text):
    return len(text)

def reading_time(words):
    return round(words / 200, 1)

def search_word_count(text, word):
    if word == "":
        return 0
    return text.lower().count(word.lower())

st.sidebar.header("Tools")
uploaded_file = st.sidebar.file_uploader("Upload file", type=["txt", "pdf"])
target = st.sidebar.number_input("Target Word Count", value=500)

search_word = st.sidebar.text_input("Search a word")

st.sidebar.subheader("Find & Replace")
find_word = st.sidebar.text_input("Find")
replace_word = st.sidebar.text_input("Replace with")

st.title("Essay Analyzer & Editor")

file_text = ""
if uploaded_file is not None:
    if uploaded_file.name.endswith(".pdf"):
        reader = PdfReader(uploaded_file)
        for page in reader.pages:
            file_text += page.extract_text()
    else:
        file_text = uploaded_file.read().decode("utf-8")

text = st.text_area("Enter or edit your essay:", value=file_text, height=200)

if find_word != "":
    revised_text = text.replace(find_word, replace_word)
else:
    revised_text = text

words = word_count(revised_text)
sentences = sentence_count(revised_text)
chars = character_count(revised_text)
time = reading_time(words)
diff = words - target

st.subheader("Statistics")
col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("Words", words)
col2.metric("Target Diff", diff)
col3.metric("Sentences", sentences)
col4.metric("Characters", chars)
col5.metric("Read Time", f"{time} min")

if search_word != "":
    count = search_word_count(revised_text, search_word)
    st.write(f"Word '{search_word}' appears: **{count}** times")

st.subheader("Revised Essay")
st.text_area("Updated text:", value=revised_text, height=200)
st.download_button("Download .txt", revised_text, file_name="essay.txt")