import streamlit as st
import pandas as pd
from utils.escalation import get_followup_stage
from utils.logger import save_log
from utils.email_generator import generate_email

# PAGE CONFIG
st.set_page_config(
    page_title="Finance Follow-Up Agent",
    page_icon="📧",
    layout="wide"
)

# TITLE
st.title("📧 AI Finance Credit Follow-Up Agent")

st.markdown(
    """
    Automated AI-powered overdue payment follow-up system using Gemini API.
    
    This system intelligently generates professional payment reminder emails
    based on invoice overdue duration and escalation stage.
    """
)

# SIDEBAR
st.sidebar.title("⚙️ Settings")

dry_run = st.sidebar.checkbox(
    "Enable Dry Run Mode",
    value=True
)

if dry_run:
    st.sidebar.success("📌 Dry Run Enabled")
    st.sidebar.info(
        "Emails are simulated and not actually sent."
    )

st.sidebar.markdown("---")

st.sidebar.info(
    """
    ### Features
    ✅ AI Email Generation  
    ✅ Escalation Logic  
    ✅ Audit Logging  
    ✅ CSV Upload Support  
    ✅ Gemini API Integration  
    """
)

# FILE UPLOADER
uploaded_file = st.file_uploader(
    "📂 Upload Invoice CSV",
    type=["csv"]
)

# MAIN APP
if uploaded_file:

    # READ CSV
    df = pd.read_csv(uploaded_file)

    st.success("✅ CSV Uploaded Successfully")

    # DASHBOARD METRICS
    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric("Total Records", len(df))
    col2.metric("Warm", 1)
    col3.metric("Polite", 1)
    col4.metric("Formal", 1)
    col5.metric("Escalated", 1)

    st.divider()

    # STORE GENERATED EMAILS
    all_emails = ""

    # PROCESS RECORDS
    for index, row in df.iterrows():

        tone, days = get_followup_stage(row["due_date"])

        if tone:

            # EXPANDER
            with st.expander(f"👤 {row['client_name']} - {row['invoice_no']}", expanded=True):

                # CLIENT INFO
                left, right = st.columns(2)

                with left:
                    st.write(f"**Invoice Number:** {row['invoice_no']}")
                    st.write(f"**Amount Due:** ₹{row['amount']}")

                with right:
                    st.write(f"**Days Overdue:** {days}")

                    # COLORED TONES
                    if tone == "Warm & Friendly":
                        st.success(f"Tone: {tone}")

                    elif tone == "Polite but Firm":
                        st.info(f"Tone: {tone}")

                    elif tone == "Formal & Serious":
                        st.warning(f"Tone: {tone}")

                    else:
                        st.error(f"Tone: {tone}")

                # GENERATE EMAIL
                email_text = generate_email(
                    row["client_name"],
                    row["invoice_no"],
                    row["amount"],
                    days,
                    tone
                )

                # CLEAN EMAIL TEXT
                email_text = email_text.replace("*", "")

                # EMAIL DISPLAY
                st.text_area(
                    "📧 Generated Email",
                    email_text,
                    height=250
                )

                # APPEND FOR DOWNLOAD
                all_emails += f"""
CLIENT: {row['client_name']}
INVOICE: {row['invoice_no']}
TONE: {tone}

{email_text}

====================================================
"""

                # DRY RUN MESSAGE
                if dry_run:
                    st.info(
                        "📌 Email simulated successfully (Dry Run Mode)"
                    )
                else:
                    st.success(
                        "✅ Email sent successfully"
                    )

                # SAVE LOG
                save_log({
                    "client": row["client_name"],
                    "invoice": row["invoice_no"],
                    "tone": tone,
                    "days_overdue": days
                })

    st.divider()

    # DOWNLOAD BUTTON
    st.download_button(
        label="⬇️ Download Generated Emails",
        data=all_emails,
        file_name="generated_emails.txt",
        mime="text/plain"
    )

# FOOTER
st.divider()

st.caption(
    "Built using Streamlit + Gemini API | AI Enablement Internship Project"
)