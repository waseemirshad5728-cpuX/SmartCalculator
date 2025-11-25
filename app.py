%%writefile app.py
import streamlit as st
import os
import math
import requests

# ===============================
# HCI COLOR SCHEME (soft, safe)
# ===============================
PRIMARY = "#2563eb"       # Blue (trust, clarity)
SECONDARY = "#f1f5f9"     # Soft gray background
TEXT = "#0f172a"          # Very dark blue for readability

st.set_page_config(page_title="Smart Calculator", page_icon="🧮", layout="centered")

# Page Styling
st.markdown(f"""
<style>
    body {{
        background-color: {SECONDARY};
    }}
    .stApp {{
        background-color: {SECONDARY};
        color: {TEXT};
    }}
</style>
""", unsafe_allow_html=True)

# ===============================
# Secret Key (Google Colab Secret)
# ===============================
GROK_API_KEY = os.environ.get("GROK_KEY")

# ===============================
# Grok API Function
# ===============================
def ask_grok(prompt):
    if not GROK_API_KEY:
        return "❌ Missing GROK_KEY environment variable."

    url = "https://api.x.ai/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {GROK_API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "grok-beta",
        "messages": [{ "role": "user", "content": prompt }]
    }

    try:
        response = requests.post(url, json=data, headers=headers, timeout=10)
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"]
    except Exception as e:
        return f"API Error: {e}"

# ===============================
# Calculator Logic
# ===============================
def calculate(a, b, operator):
    try:
        a = float(a)
        b = float(b)

        if operator == "+": return a + b
        if operator == "-": return a - b
        if operator == "*": return a * b
        if operator == "/": return "∞" if b == 0 else a / b
        if operator == "^": return math.pow(a, b)

        return "Invalid Operator"
    except:
        return "Invalid Input"

# ===============================
# UI Section
# ===============================
st.title("🧮 Smart GUI Calculator")

col1, col2 = st.columns(2)

with col1:
    num1 = st.text_input("Enter Number 1")

with col2:
    num2 = st.text_input("Enter Number 2")

operator = st.selectbox("Select Operation", ["+", "-", "*", "/", "^"])

if st.button("Calculate"):
    result = calculate(num1, num2, operator)
    st.success(f"Result = {result}")

# -------------------------------
# Grok Assistant Section
# -------------------------------
with st.expander("🤖 Ask Grok AI"):
    user_q = st.text_input("Ask something to Grok:")
    if st.button("Ask Grok"):
        st.info(ask_grok(user_q))
