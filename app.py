import streamlit as st
import pandas as pd
import joblib

# Page Configuration - MUST BE FIRST
st.set_page_config(
    page_title="LoanPredict AI",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Load Models
@st.cache_resource
def load_model():
    return joblib.load("loan_model.pkl")

@st.cache_resource
def load_columns():
    return joblib.load("columns.pkl")

model = load_model()
columns = load_columns()

# Custom CSS for Premium Design
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&display=swap');
    
    html, body, [class*="css"]  {
        font-family: 'Outfit', sans-serif;
    }
    
    /* Main Background & Gradient */
    .stApp {
        background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 100%);
        color: #f8fafc;
    }
    
    /* Header Typography */
    h1 {
        font-weight: 700 !important;
        font-size: 3.5rem !important;
        background: linear-gradient(to right, #38bdf8, #818cf8);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem !important;
        text-align: center;
    }
    
    .subtitle {
        text-align: center;
        color: #94a3b8;
        font-size: 1.2rem;
        margin-bottom: 3rem;
        font-weight: 300;
    }

    /* Glassmorphism Columns */
    [data-testid="column"] {
        background: rgba(255, 255, 255, 0.03);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 20px;
        padding: 1.5rem;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.3);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    
    [data-testid="column"]:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 40px 0 rgba(0, 0, 0, 0.4);
    }
    
    /* Input Styling */
    .stNumberInput > div > div > input, .stSelectbox > div > div > div {
        background-color: rgba(15, 23, 42, 0.6) !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        color: white !important;
        border-radius: 10px !important;
    }
    
    .stNumberInput > div > div > input:focus, .stSelectbox > div > div > div:focus {
        border-color: #38bdf8 !important;
        box-shadow: 0 0 0 1px #38bdf8 !important;
    }
    
    /* Button Styling */
    .stButton > button {
        width: 100%;
        background: linear-gradient(135deg, #38bdf8 0%, #4f46e5 100%);
        color: white;
        border: none;
        padding: 0.75rem 2rem;
        font-size: 1.25rem;
        font-weight: 600;
        border-radius: 12px;
        transition: all 0.3s ease;
        margin-top: 2rem;
    }
    
    .stButton > button:hover {
        transform: scale(1.02);
        box-shadow: 0 0 20px rgba(56, 189, 248, 0.5);
        color: white;
        border: none;
    }
    
    /* Success/Error Alerts */
    .stAlert {
        border-radius: 15px;
        border: none;
    }
    
    /* Label text */
    label, .st-emotion-cache-1j02tns, p, h3 {
        color: #cbd5e1 !important;
    }
    
    /* Fix header inside columns */
    [data-testid="column"] h3 {
        margin-top: 0;
        padding-bottom: 10px;
        border-bottom: 1px solid rgba(255,255,255,0.1);
        margin-bottom: 20px;
    }
</style>
""", unsafe_allow_html=True)

st.markdown("<h1>LoanPredict AI</h1>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Intelligent Loan Approval System powered by Machine Learning</div>", unsafe_allow_html=True)

# Layout
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("### 👤 Personal Details")
    dependents = st.number_input("Number of Dependents", 0, 10, 1)
    education = st.selectbox("Education Level", ["Graduate", "Not Graduate"])
    self_emp = st.selectbox("Self Employed", ["Yes", "No"])

with col2:
    st.markdown("### 💼 Financial Profile")
    income = st.number_input("Annual Income (₹)", 100000, 100000000, 5000000, step=50000)
    loan = st.number_input("Requested Loan Amount (₹)", 100000, 50000000, 1000000, step=50000)
    term = st.number_input("Loan Term (Years)", 1, 30, 10)
    cibil = st.number_input("CIBIL Score", 300, 900, 700)

with col3:
    st.markdown("### 🏦 Asset Declaration")
    res = st.number_input("Residential Assets (₹)", 0, 50000000, 1000000, step=100000)
    com = st.number_input("Commercial Assets (₹)", 0, 50000000, 1000000, step=100000)
    lux = st.number_input("Luxury Assets (₹)", 0, 50000000, 1000000, step=100000)
    bank = st.number_input("Bank Assets (₹)", 0, 50000000, 1000000, step=100000)

st.markdown("---")

# Centered predict button
_, center_col, _ = st.columns([1, 2, 1])
with center_col:
    predict_btn = st.button("Analyze & Predict Eligibility 🚀")

if predict_btn:
    # Processing inputs
    education_val = 1 if education == "Graduate" else 0
    self_emp_val = 1 if self_emp == "Yes" else 0

    sample = pd.DataFrame([[
        dependents,
        education_val,
        self_emp_val,
        income,
        loan,
        term,
        cibil,
        res,
        com,
        lux,
        bank
    ]], columns=columns)

    # Spinner animation during prediction
    with st.spinner("Our AI is analyzing the profile..."):
        prediction = model.predict(sample)

    st.markdown("<br>", unsafe_allow_html=True)
    
    # Results
    if prediction[0] == 1:
        st.success("✅ **Loan Approved!** The applicant meets all the criteria for this loan.")
        st.balloons()
    else:
        st.error("❌ **Loan Rejected!** The applicant does not meet the eligibility requirements based on the provided profile.")
