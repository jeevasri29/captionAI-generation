import streamlit as st
import google.generativeai as genai
from PIL import Image
from dotenv import load_dotenv
import os

# ==========================
# PAGE CONFIG
# ==========================
st.set_page_config(
    page_title="CaptionAI",
    page_icon="📸",
    layout="wide"
)

# ==========================
# LOAD CSS
# ==========================
if os.path.exists("styles.css"):
    with open("styles.css") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

# ==========================
# GEMINI CONFIG
# ==========================
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("Gemini API Key not found in .env file")
    st.stop()

genai.configure(api_key=api_key)

model = genai.GenerativeModel("gemini-2.5-flash")

# ==========================
# SIDEBAR
# ==========================
with st.sidebar:

    st.markdown("""
    <h1 style='color:#6c4df6;'>
    📸 CaptionAI
    </h1>
    """, unsafe_allow_html=True)

    st.caption("AI Social Media Assistant")

    st.markdown("---")

    st.markdown("## ⚙️ Settings")

    platform = st.selectbox(
        "Choose Platform",
        ["Instagram", "LinkedIn", "Facebook"]
    )

    tone = st.selectbox(
        "Choose Tone",
        ["Casual", "Professional", "Motivational", "Funny"]
    )

    st.markdown("---")

    st.info(
        "💡 Upload a clear image to get the best captions."
    )

    if os.path.exists("assets/robot.png"):
        st.image(
            "assets/robot.png",
            use_container_width=True
        )

# ==========================
# HEADER
# ==========================
st.markdown("""
<h1 class='main-title'>
✨ Generate social media captions from images
</h1>
""", unsafe_allow_html=True)

st.markdown("""
<p style='font-size:20px;color:#555;'>
Upload an image, choose your platform and tone,
and let AI do the magic!
</p>
""", unsafe_allow_html=True)

st.write("")

# ==========================
# UPLOAD + PREVIEW
# ==========================
left, right = st.columns(2)

with left:

    st.markdown("""
    <div class='upload-card'>
    <h2 class='card-title'>📤 Upload Image</h2>
    </div>
    """, unsafe_allow_html=True)

    uploaded_file = st.file_uploader(
        "Upload Image",
        type=["jpg", "jpeg", "png"]
    )

with right:

    st.markdown("""
    <div class='preview-card'>
    <h2 class='card-title'>🖼️ Image Preview</h2>
    </div>
    """, unsafe_allow_html=True)

    if uploaded_file:
        preview = Image.open(uploaded_file)

        st.image(
            preview,
            width=300
        )

# ==========================
# GENERATE BUTTON
# ==========================
st.write("")

generate = st.button(
    "✨ Generate Caption",
    use_container_width=True
)

# ==========================
# GENERATE CAPTION
# ==========================
if uploaded_file and generate:

    image = Image.open(uploaded_file)

    prompt = f"""
    Analyze this image carefully.

    Generate a {tone} social media caption
    suitable for {platform}.

    Requirements:
    - Add emojis
    - Make it engaging
    - Add 5 hashtags
    """

    try:

        with st.spinner("Generating caption..."):

            response = model.generate_content(
                [prompt, image]
            )

            caption_text = response.text

        st.success("Caption Generated Successfully!")

        st.write("")

        st.markdown("""
        <h2 style='color:#6c4df6'>
        📝 Generated Caption
        </h2>
        """, unsafe_allow_html=True)

        st.markdown(
            f"""
            <div class='caption-card'>
            {caption_text}
            </div>
            """,
            unsafe_allow_html=True
        )

        st.write("")

        st.markdown("### #️⃣ Suggested Hashtags")

        hashtags = [
            "#AI",
            "#ContentCreation",
            "#SocialMedia",
            "#Marketing",
            "#CaptionAI",
            "#Innovation"
        ]

        chips = ""

        for tag in hashtags:
            chips += f"""
            <span class='chip'>
            {tag}
            </span>
            """

        st.markdown(
            chips,
            unsafe_allow_html=True
        )

        st.write("")

        st.download_button(
            "📄 Download Caption",
            caption_text,
            file_name="caption.txt"
        )

    except Exception as e:
        st.error(f"Error: {e}")