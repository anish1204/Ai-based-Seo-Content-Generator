import streamlit as st
from backend.ollama_client import generate_blog

st.set_page_config(layout="wide")

# Title
st.title("🧠 Your SEO Writing Companion")

st.subheader("Craft perfect blogs with AI-powered SEO optimization")

# Sidebar for input
with st.sidebar:
    st.title("Input Blog Details")
    st.subheader("Customize your blog")

    blog_title = st.text_input("Blog Title")
    keywords = st.text_input("Keywords (comma-separated)")
    num_words = st.slider("Number of Words", min_value=250, max_value=2000, step=250)
    num_images = st.number_input("Number of Images", min_value=1, max_value=5, step=1)
    model_choice = st.selectbox("Select Model", ["mistral", "llama3", "gemma2"])
    submit_button = st.button("🚀 Generate Blog")

if submit_button:
    if not blog_title or not keywords:
        st.warning("Please enter both Blog Title and Keywords.")
    else:
        with st.spinner("Generating your SEO blog... This may take a moment ⏳"):
            blog_content = generate_blog(blog_title, keywords, num_words, num_images, model_choice)
        
        st.success("✅ Blog Generated Successfully!")
        st.write(blog_content)

        # Optional download button
        st.download_button("📥 Download Blog", blog_content, file_name="seo_blog.txt")
