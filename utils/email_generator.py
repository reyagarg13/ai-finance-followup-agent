import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-3.1-flash-lite")

def generate_email(client_name, invoice_no, amount, days_overdue, tone):

    prompt = f"""
    Generate a professional payment follow-up email.

    Client Name: {client_name}
    Invoice Number: {invoice_no}
    Amount Due: ₹{amount}
    Days Overdue: {days_overdue}
    Tone: {tone}

    Requirements:
    - Professional business language
    - Keep concise
    - No placeholders
    - No markdown formatting
    - Mention invoice number
    - Mention overdue duration
    - Ask politely for payment
    - End email with:

    Finance Department
    ABC Corporation
    """

    response = model.generate_content(prompt)

    return response.text