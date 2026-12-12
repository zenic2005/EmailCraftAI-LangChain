
import streamlit as st
from email_generator import generate_email

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="EmailCraft AI",
    page_icon="✉️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #0f172a;
    color: #f8fafc;
}

[data-testid="stSidebar"] {
    background-color: #111827;
    border-right: 1px solid #334155;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1400px;
}

.hero-container {
    background: linear-gradient(
        135deg, #312e81, #4338ca, #1e3a8a
    );
    padding: 35px;
    border-radius: 18px;
    margin-bottom: 25px;
}

.hero-title {
    font-size: 42px;
    font-weight: 800;
    color: white;
    margin-bottom: 8px;
}

.hero-description {
    color: #e0e7ff;
    font-size: 16px;
}

.feature-card {
    background-color: #1e293b;
    border: 1px solid #334155;
    padding: 20px;
    border-radius: 14px;
    min-height: 125px;
    margin-bottom: 20px;
}

.feature-title {
    color: #a5b4fc;
    font-size: 18px;
    font-weight: 700;
}

.feature-description {
    color: #cbd5e1;
    font-size: 14px;
    margin-top: 8px;
}

.stButton > button[kind="primary"] {
    background: linear-gradient(
        90deg, #4f46e5, #7c3aed
    );
    color: white;
    border: none;
    border-radius: 10px;
    min-height: 48px;
    font-weight: 600;
}

.stButton > button[kind="primary"]:hover {
    background: #4338ca;
    color: white;
}

.footer {
    text-align: center;
    color: #94a3b8;
    padding: 20px;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# SESSION STATE
# ==========================================

if "generated_email" not in st.session_state:
    st.session_state.generated_email = ""

if "email_history" not in st.session_state:
    st.session_state.email_history = []

if "last_inputs" not in st.session_state:
    st.session_state.last_inputs = None

if "email_editor" not in st.session_state:
    st.session_state.email_editor = ""

# ==========================================
# HERO SECTION
# ==========================================

st.markdown("""
<div class="hero-container">
    <div class="hero-title">
        ✉️ EmailCraft AI
    </div>
    <div class="hero-description">
        Generate professional, personalized and
        meaningful emails in seconds using
        Artificial Intelligence.
    </div>
</div>
""", unsafe_allow_html=True)

# ==========================================
# FEATURE CARDS
# ==========================================

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-title">
            ✨ Smart Email Generation
        </div>
        <div class="feature-description">
            Generate personalized emails based on
            your purpose and requirements.
        </div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-title">
            🎯 Customizable Output
        </div>
        <div class="feature-description">
            Choose email type, tone, length
            and preferred language.
        </div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-title">
            🔒 Local AI Model
        </div>
        <div class="feature-description">
            Powered by Ollama and LangChain
            without requiring paid API keys.
        </div>
    </div>
    """, unsafe_allow_html=True)

# ==========================================
# SIDEBAR SETTINGS
# ==========================================

with st.sidebar:

    st.title("⚙️ Email Settings")

    st.caption("Customize your generated email")

    st.divider()

    email_type = st.selectbox(
        "📧 Email Type",
        [
            "Internship Application",
            "Job Application",
            "Leave Application",
            "Follow-up Email",
            "Meeting Request",
            "Apology Email",
            "Complaint Email",
            "Thank-you Email",
            "General Email"
        ]
    )

    tone = st.selectbox(
        "🎭 Writing Tone",
        [
            "Professional",
            "Formal",
            "Casual",
            "Polite",
            "Persuasive"
        ]
    )

    email_length = st.radio(
        "📏 Email Length",
        ["Short", "Medium", "Detailed"]
    )

    language = st.selectbox(
        "🌐 Output Language",
        ["English", "Hindi", "Gujarati"]
    )

    st.divider()

    st.subheader("🤖 Model Information")

    st.info("""
    **Model:** Llama 3.2 1B

    **Provider:** Ollama

    **Framework:** LangChain

    **Inference:** Local
    """)

    st.divider()

    st.metric(
        "Emails Generated",
        len(st.session_state.email_history)
    )

# ==========================================
# EMAIL GENERATION FUNCTION
# ==========================================

def process_email(inputs):

    try:

        with st.spinner("Crafting your email..."):

            result = generate_email(**inputs)

        if not isinstance(result, str) or not result.strip():

            st.error("The model returned an empty response.")
            return False

        st.session_state.generated_email = result

        st.session_state.email_editor = result

        st.session_state.last_inputs = inputs.copy()

        st.session_state.email_history.insert(
            0,
            {
                "recipient": inputs["recipient"],
                "email_type": inputs["email_type"],
                "tone": inputs["tone"],
                "email": result
            }
        )

        return True

    except Exception as e:

        st.error(f"Email generation failed: {e}")

        return False

# ==========================================
# MAIN APPLICATION TABS
# ==========================================

compose_tab, history_tab, about_tab = st.tabs(
    [
        "✍️ Compose Email",
        "📚 Email History",
        "ℹ️ About"
    ]
)

# ==========================================
# COMPOSE EMAIL TAB
# ==========================================

with compose_tab:

    input_col, output_col = st.columns(
        [1, 1],
        gap="large"
    )

    # --------------------------------------
    # INPUT SECTION
    # --------------------------------------

    with input_col:

        st.subheader("📝 Compose Your Email")

        st.caption(
            "Provide the information required "
            "to generate your email."
        )

        with st.container(border=True):

            sender_col, recipient_col = st.columns(2)

            with sender_col:

                sender_name = st.text_input(
                    "Sender Name",
                    placeholder="Enter your name"
                )

            with recipient_col:

                recipient = st.text_input(
                    "Recipient",
                    placeholder="e.g. HR Manager"
                )

            purpose = st.text_area(
                "Email Purpose",
                placeholder=(
                    "Describe why you want to "
                    "write this email..."
                ),
                height=160
            )

            additional_details = st.text_area(
                "Additional Information (Optional)",
                placeholder=(
                    "Enter skills, experience, dates "
                    "or other relevant information..."
                ),
                height=160
            )

            st.caption(
                "Provide specific details for "
                "more personalized results."
            )

            generate_button = st.button(
                "✨ Generate Email",
                type="primary",
                use_container_width=True
            )

            regenerate_button = st.button(
                "🔄 Regenerate Previous Email",
                use_container_width=True,
                disabled=(
                    st.session_state.last_inputs is None
                )
            )

        # ----------------------------------
        # GENERATE EMAIL
        # ----------------------------------

        if generate_button:

            if not sender_name.strip():

                st.warning("Please enter the sender name.")

            elif not recipient.strip():

                st.warning("Please enter the recipient.")

            elif not purpose.strip():

                st.warning("Please enter the email purpose.")

            else:

                inputs = {
                    "sender_name": sender_name.strip(),
                    "recipient": recipient.strip(),
                    "email_type": email_type,
                    "purpose": purpose.strip(),
                    "tone": tone,
                    "email_length": email_length,
                    "language": language,
                    "additional_details":
                        additional_details.strip()
                }

                if process_email(inputs):

                    st.success(
                        "Email generated successfully!"
                    )

        # ----------------------------------
        # REGENERATE EMAIL
        # ----------------------------------

        if regenerate_button:

            if st.session_state.last_inputs:

                if process_email(
                    st.session_state.last_inputs
                ):

                    st.success(
                        "Email regenerated successfully!"
                    )

    # --------------------------------------
    # OUTPUT SECTION
    # --------------------------------------

    with output_col:

        st.subheader("📨 Generated Email")

        st.caption(
            "Review, edit and download "
            "your AI-generated email."
        )

        if st.session_state.generated_email:

            with st.container(border=True):

                edited_email = st.text_area(
                    "Email Editor",
                    height=420,
                    key="email_editor",
                    label_visibility="collapsed"
                )

                # --------------------------
                # EMAIL STATISTICS
                # --------------------------

                words = len(edited_email.split())
                characters = len(edited_email)

                metric1, metric2 = st.columns(2)

                with metric1:

                    st.metric(
                        "Word Count",
                        words
                    )

                with metric2:

                    st.metric(
                        "Characters",
                        characters
                    )

                # --------------------------
                # DOWNLOAD AND RESET
                # --------------------------

                download_col, clear_col = st.columns(2)

                with download_col:

                    st.download_button(
                        label="📥 Download Email",
                        data=edited_email,
                        file_name="generated_email.txt",
                        mime="text/plain",
                        use_container_width=True
                    )

                with clear_col:

                    def clear_output():

                        st.session_state.generated_email = ""
                        st.session_state.email_editor = ""

                    st.button(
                        "🗑️ Clear Output",
                        use_container_width=True,
                        on_click=clear_output
                    )

        else:

            with st.container(border=True):

                st.info("""
                Your generated email will appear here.

                Complete the form and click
                **Generate Email** to get started.
                """)

                st.markdown("""
                ### Your email will include:

                - A meaningful subject line
                - An appropriate greeting
                - A well-structured email body
                - Your preferred writing tone
                - A suitable closing
                - Your sender name
                """)

# ==========================================
# EMAIL HISTORY TAB
# ==========================================

with history_tab:

    st.subheader("📚 Email Generation History")

    st.caption(
        "View emails generated during "
        "your current session."
    )

    if st.session_state.email_history:

        st.metric(
            "Total Emails",
            len(st.session_state.email_history)
        )

        for index, item in enumerate(
            st.session_state.email_history
        ):

            with st.expander(
                f"{item['email_type']} | "
                f"{item['recipient']}"
            ):

                st.write(
                    f"**Tone:** {item['tone']}"
                )

                st.text(item["email"])

                st.download_button(
                    "📥 Download Email",
                    data=item["email"],
                    file_name=f"email_{index + 1}.txt",
                    mime="text/plain",
                    key=f"download_history_{index}"
                )

        if st.button("🗑️ Clear Email History"):

            st.session_state.email_history = []

            st.rerun()

    else:

        st.info("No emails generated yet.")

# ==========================================
# ABOUT TAB
# ==========================================

with about_tab:

    st.header("About EmailCraft AI")

    st.write("""
    EmailCraft AI is an AI-powered email generation
    application that helps users create professional,
    academic and personal emails based on their
    requirements.
    """)

    st.subheader("🛠️ Technology Stack")

    tech1, tech2, tech3, tech4 = st.columns(4)

    tech1.info("🐍 Python")
    tech2.info("🔗 LangChain")
    tech3.info("🤖 Ollama")
    tech4.info("🎨 Streamlit")

    st.subheader("⚙️ How It Works")

    st.code("""
User Input
    ↓
PromptTemplate
    ↓
ChatOllama
    ↓
StrOutputParser
    ↓
Generated Email
    """, language="text")

    st.subheader("👨‍💻 Developer")

    st.write("**Zenic Tandel**")

    st.caption(
        "Developed as part of my "
        "Generative AI learning journey."
    )

# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown("""
<div class="footer">
    EmailCraft AI |
    Built with Python, LangChain,
    Ollama and Streamlit
</div>
""", unsafe_allow_html=True)
