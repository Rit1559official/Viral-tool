import streamlit as st
import google.generativeai as genai

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="India Creative Hub AI",
    page_icon="🇮🇳",
    layout="wide"
)

# --- STYLE ---
st.markdown("""
<style>
    .stButton>button {
        width: 100%;
        background-color: #FF4B4B;
        color: white;
        font-weight: bold;
        padding: 10px;
    }
</style>
""", unsafe_allow_html=True)

# --- SIDEBAR (API KEY) ---
with st.sidebar:
    st.title("⚙️ Settings")
    api_key = st.text_input("🔑 Google API Key yahan dalein:", type="password")
    st.info("Apni 'AIza...' wali key yahan paste karein.")

# --- MAIN APP ---
st.title("🚀 India Creative Hub AI")
st.subheader("Viral Content Generator (Pro Version)")

topic = st.text_area("✍️ Topic likhiye:", height=100, placeholder="Eg: 2026 mein paise kaise kamaye...")

# --- MAGIC BUTTON ---
if st.button("✨ GENERATE MAGIC ✨"):
    if not api_key:
        st.error("❌ Pehle Sidebar (Left side) mein API Key dalo bhai!")
    elif not topic:
        st.warning("⚠️ Kuch topic toh likho!")
    else:
        try:
            # CONNECT TO GOOGLE
            genai.configure(api_key=api_key)
            
            # YAHAN CHANGE KIYA HAI (Stable Model)
            model = genai.GenerativeModel('gemini-pro')
            
            with st.spinner("🤖 AI Script likh raha hai..."):
                
                # REQUEST 1: REEL SCRIPT
                st.header("🎥 Instagram Reel Script")
                prompt_reel = f"""
                Act as an Indian Content Creator.
                Topic: {topic}
                Write a Viral Reel Script in Hinglish.
                Format:
                1. 3 Catchy Hooks.
                2. Script Table (Time | Visual | Audio).
                3. Caption & Hashtags.
                """
                response = model.generate_content(prompt_reel)
                st.markdown(response.text)
                
                st.divider()
                
                # REQUEST 2: LINKEDIN POST
                st.header("💼 Professional Post")
                prompt_post = f"Write a professional LinkedIn post about '{topic}' with emojis."
                response_post = model.generate_content(prompt_post)
                st.markdown(response_post.text)
                
                st.success("Badhai ho! Content ban gaya! 🎉")

        except Exception as e:
            st.error(f"Error aaya: {e}")
            st.error("Check karein ki API Key sahi hai ya nahi.")

st.markdown("---")
st.write("Developed by Ritesh Sharma")
