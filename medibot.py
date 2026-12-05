import streamlit as st
import os
import time
import uuid
import hashlib

from dotenv import load_dotenv
from PIL import Image

from graph.medical_graph import medical_graph


# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(
    page_title="MediBot AI",
    page_icon="🩺",
    layout="wide"
)


# ---------------- LOAD ENV ---------------- #

load_dotenv()






# ---------------- IMAGE STORAGE ---------------- #

UPLOAD_FOLDER = "uploaded_images"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# ---------------- SIMPLE CSS ---------------- #

st.markdown("""
<style>

.block-container{
    padding-top:2rem;
}

.small-box{
    padding:15px;
    border-radius:12px;
    background-color:#f5f7fa;
    border:1px solid #e6e6e6;
    text-align:center;
}

</style>
""", unsafe_allow_html=True)


# ---------------- SIDEBAR ---------------- #




# ---------------- HEADER ---------------- #

st.title("🩺 MediBot AI")

st.caption("AI Powered Medical Assistant")


# ---------------- DASHBOARD ---------------- #

col1, col2, col3 = st.columns(3)

with col1:

    st.markdown("""
    <div class="small-box">
    📚<br>
    <b>Medical Encyclopedia</b>
    </div>
    """, unsafe_allow_html=True)

with col2:

    st.markdown("""
    <div class="small-box">
    🤖<br>
    <b>Agentic AI + Medical RAG</b>
    </div>
    """, unsafe_allow_html=True)

with col3:

    st.markdown("""
    <div class="small-box">
    🖼️<br>
    <b>Image Analysis</b>
    </div>
    """, unsafe_allow_html=True)

st.divider()




# ---------------- SESSION STATE ---------------- #

if "messages" not in st.session_state:

    st.session_state.messages = []


# ---------------- DISPLAY HISTORY ---------------- #

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# ---------------- IMAGE UPLOAD ---------------- #

# ---------------- IMAGE UPLOAD ---------------- #

# ---------------- IMAGE UPLOAD ---------------- #

with st.sidebar:

    st.title("🩺 MediBot AI")

    st.caption("Medical RAG Assistant")

    st.markdown("### Features")

    st.markdown("""
    ✅ Medical Chat  
    ✅ PDF Knowledge Base  
    ✅ Medical Image Analysis  
    ✅ Reference Pages  
    """)

    st.warning("⚠️ Educational Use Only")

    st.divider()

    st.markdown("### 📸 Medical Image Analysis")

    uploaded_file = st.file_uploader(
        "Upload an image",
        type=["png", "jpg", "jpeg"]
    )

    if uploaded_file:

        image_bytes = uploaded_file.getvalue()

        image_hash = hashlib.md5(image_bytes).hexdigest()

        if "last_analyzed_image" not in st.session_state:
            st.session_state.last_analyzed_image = None

        unique_name = f"{uuid.uuid4()}.png"

        image_path = os.path.join(
            UPLOAD_FOLDER,
            unique_name
        )

        with open(image_path, "wb") as f:
            f.write(image_bytes)

        image = Image.open(image_path)

        st.image(
            image,
            caption="Uploaded Image",
            width=250
        )

        if st.session_state.last_analyzed_image != image_hash:

            with st.spinner("🧠 Analyzing image..."):

                

                graph_result = medical_graph.invoke({
                    "query": prompt,
                    "conversation_history": st.session_state.messages
})

                image_result = graph_result.get(
                    "final_answer",
                    "Unable to analyze the image."
                )

                st.session_state.image_analysis = image_result
                st.session_state.last_analyzed_image = image_hash

        else:

            image_result = st.session_state.get(
                "image_analysis",
                "Unable to analyze the image."
            )

        st.markdown("#### 🧠 Analysis")

        st.write(image_result)

# ---------------- CHAT INPUT ---------------- #

prompt = st.chat_input(
    "Ask your medical question..."
)


# ---------------- RESPONSE ---------------- #

if prompt:

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):

        st.markdown(prompt)

    with st.spinner("🧠 Thinking..."):

        time.sleep(1)

        graph_result = medical_graph.invoke({
            "query": prompt
        })

        result = graph_result.get(
            "final_answer",
            "I was unable to generate a response."
        )

        source_documents = graph_result.get(
            "retrieved_documents",
            []
        )

    st.session_state.messages.append({
        "role": "assistant",
        "content": result
    })

    with st.chat_message("assistant"):

        st.markdown(result)

        # ---------------- SOURCE REFERENCES ---------------- #

        if source_documents:

            with st.expander("📚 Source References"):

                shown_pages = set()

                for doc in source_documents:

                    page_number = doc.metadata.get("page")

                    source_text = doc.page_content[:400]

                    st.markdown(
                        f"### 📄 Page {page_number + 1}"
                    )

                    st.write(source_text)

                    image_path = (
                        f"page_images/page_{page_number + 1}.png"
                    )

                    if os.path.exists(image_path):

                        if image_path not in shown_pages:

                            st.image(
                                image_path,
                                caption=f"Reference Page {page_number + 1}",
                                width=500
                            )

                            shown_pages.add(image_path)

# ---------------- FOOTER ---------------- #

st.divider()

st.caption(
    "⚠️ MediBot AI is for educational purposes only."
)