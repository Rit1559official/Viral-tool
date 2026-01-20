import streamlit as st
import google.generativeai as genai

# --- PAGE CONFIGURATION (Pro Look) ---
st.set_page_config(
    page_title="India Creative Hub AI",
    page_icon="🇮🇳",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- CUSTOM STYLES ---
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

# --- SIDEBAR (Settings) ---
with st.sidebar:
    st.title("⚙️ Control Panel")
    # Secure API Key Input
    api_key = st.text_input("🔑 Google API Key yahan dalein:", type="password")
    st.info("Ye key safe rahegi, kahin save nahi hogi.")
    
    st.divider()
    
    # Advanced Settings
    language = st.selectbox("Language", ["Hinglish (India)", "Hindi", "English (Global)"])
    tone = st.select_slider("Tone", options=["Funny", "Emotional", "Professional"])

# --- MAIN APP ---
st.title("🚀 India Creative Hub AI")
st.subheader("World's Best Viral Content Engine")

# User Input
topic = st.text_area("✍️ Topic likhiye:", height=100, placeholder="Eg: Students ke liye side business ideas...")

# --- AI LOGIC ---
def generate_viral_content(platform_prompt):
    if not api_key:
        st.error("⚠️ Pehle Sidebar mein API Key dalein!")
        return None
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-1.5-flash')
        full_prompt = f"Act as a Viral Content Expert for {language}. Tone: {tone}. Topic: {topic}. {platform_prompt}"
        return model.generate_content(full_prompt).text
    except Exception as e:
        st.error(f"Error: {e}")
        return None

# --- GENERATE BUTTON ---
if st.button("✨ GENERATE MAGIC ✨"):
    if not topic:
        st.warning("Kuch topic toh likho bhai!")
    else:
        # Tabs for different platforms
        tab1, tab2 = st.tabs(["🎥 Instagram Reel", "💼 LinkedIn Post"])
        
        with tab1:
            with st.spinner("Writing Reel..."):
                res = generate_viral_content("Create a viral Reel script with 3 hooks and a table for visual/audio.")
                if res: st.markdown(res)
        
        with tab2:
            with st.spinner("Writing Post..."):
                res = generate_viral_content("Create a professional LinkedIn post with emojis.")
                if res: st.markdown(res)

st.markdown("---")
st.write("Developed by Ritesh Sharma")
      
