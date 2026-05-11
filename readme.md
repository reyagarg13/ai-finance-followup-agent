# 📧 AI Finance Credit Follow-Up Agent

An AI-powered finance automation system that generates intelligent payment reminder emails based on invoice overdue duration and escalation stage using the Gemini API.

Built as part of an AI Enablement Internship Assignment.

---

# 🚀 Project Overview

Managing overdue invoices manually is time-consuming and inconsistent.
This project automates the credit follow-up workflow by:

* Uploading invoice records through CSV
* Detecting overdue payments
* Applying escalation logic
* Generating professional AI-powered reminder emails
* Maintaining audit logs
* Supporting safe dry-run testing

The system uses Google Gemini API to dynamically generate contextual and professional payment follow-up emails.

---

# ✨ Features

## ✅ AI Email Generation

Uses Gemini API to generate professional payment reminder emails dynamically.

## ✅ Escalation Logic

Automatically adjusts tone based on overdue duration:

* Warm & Friendly
* Polite but Firm
* Formal & Serious
* Escalate to Finance Team

## ✅ CSV Upload Support

Upload invoice data directly through the Streamlit interface.

## ✅ Dashboard Metrics

Displays invoice tracking metrics and escalation stages.

## ✅ Audit Logging

Stores invoice processing activity for monitoring and tracking.

## ✅ Dry Run Mode

Allows safe simulation without actually sending emails.

## ✅ Download Generated Emails

Exports generated follow-up emails into a downloadable text file.

---

# 🛠️ Tech Stack

| Technology | Purpose                   |
| ---------- | ------------------------- |
| Python     | Core Programming Language |
| Streamlit  | Frontend UI               |
| Pandas     | CSV Processing            |
| Gemini API | AI Email Generation       |
| dotenv     | API Key Management        |
| JSON       | Audit Logging             |

---

# 🧠 AI Workflow

```text
Upload CSV
	↓
Read Invoice Data
	↓
Calculate Overdue Duration
	↓
Determine Escalation Stage
	↓
Generate AI Email using Gemini API
	↓
Display Results on Dashboard
	↓
Store Audit Logs
	↓
Download Generated Emails
```

---

# 📂 Project Structure

```text
finance-followup-agent/
│
├── app.py
├── requirements.txt
├── README.md
├── .env
│
├── sample_data/
│   └── invoices.csv
│
├── logs/
│   └── audit_log.json
│
├── outputs/
│   └── generated_emails.txt
│
└── utils/
    ├── escalation.py
    ├── logger.py
    └── email_generator.py
```

---

# ⚙️ Installation & Setup

## 1️⃣ Clone Repository

```bash
git clone <your-github-repo-link>
cd finance-followup-agent
```

---

## 2️⃣ Create Virtual Environment

### Windows

```bash
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### Mac/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4️⃣ Configure Environment Variables

Create a `.env` file:

```env
GEMINI_API_KEY=your_api_key_here
```

---

## 5️⃣ Run Application

```bash
streamlit run app.py
```

---

# 📊 Escalation Logic

| Days Overdue | Tone                     |
| ------------ | ------------------------ |
| 1–7 Days     | Warm & Friendly          |
| 8–14 Days    | Polite but Firm          |
| 15–21 Days   | Formal & Serious         |
| 22+ Days     | Escalate to Finance Team |

---

# 🔐 Security & Safety Measures

The following safety practices were implemented:

* API keys stored securely using `.env`
* No hardcoded credentials
* Dry-run mode for safe testing
* Input validation through CSV parsing
* Audit logging for traceability
* No real email sending during testing
* Controlled escalation workflow

---

# 📧 Sample AI Generated Email

```text
Subject: Friendly Reminder for Invoice INV-1001

Dear Rajesh Kumar,

We hope you are doing well.

This is a gentle reminder regarding Invoice INV-1001 amounting to ₹45,000, which is currently overdue by 5 days.

We kindly request you to process the payment at your earliest convenience.

Please feel free to contact us if you require any clarification.

Regards,
Finance Department
ABC Corporation
```

---

# 📸 Screenshots

## Dashboard

(Add Screenshot Here)

## AI Generated Email

(Add Screenshot Here)

## Escalation Workflow

(Add Screenshot Here)

---

# 📈 Future Improvements

* Real email sending integration
* PDF invoice support
* Admin authentication
* Database integration
* Analytics dashboard
* Multi-user support
* Automated scheduling

---

# 🎥 Demo Video

(Add Demo Video Link Here)

---

# 📄 Presentation

(Add PPT/Slides Link Here)

---

# 👨‍💻 Author

Reya

Built for AI Enablement Internship Assignment.

---

# 📜 License

This project is developed for educational and internship evaluation purposes.
