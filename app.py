import streamlit as st

st.set_page_config(
    page_title="🛒 Online Shopper ML Project",
    page_icon="🧠",
    layout="wide"
)

# =====================
# SIDEBAR
# =====================
st.sidebar.title("📂 Navigation")
st.sidebar.markdown("""
🔍 **Project Sections**
- 📊 Exploratory Data Analysis
- 🤖 Machine Learning Modeling
- 🔮 Interactive Prediction
""")

st.sidebar.info(
    "📌 **End-to-End Machine Learning Project**\n\n"
    "This project demonstrates a complete Data Science workflow:\n"
    "from raw data analysis to a deployed predictive model."
)

# =====================
# MAIN TITLE
# =====================
st.title("🛒 Online Shopper Purchase Prediction")
st.caption("🧠 End-to-End Machine Learning Portfolio Project")

st.markdown("---")

# =====================
# PROJECT OVERVIEW
# =====================
st.subheader("📌 Project Overview")

st.markdown("""
This project aims to **predict whether an e-commerce website visitor is likely to make a purchase (Revenue)** 
based on their browsing behavior during a session.

The Machine Learning model can help businesses to:
- 🎯 Identify **high purchase-intent users**
- 💰 Optimize marketing and promotional strategies
- 📊 Support data-driven business decisions
""")

# =====================
# DATASET DESCRIPTION
# =====================
st.subheader("📊 Dataset Description")

st.markdown("""
The dataset used is the **Online Shoppers Purchasing Intention Dataset**, 
which contains session-level data from an e-commerce website.

🔹 **Target Variable**
- `Revenue = 1` → The visitor makes a purchase  
- `Revenue = 0` → The visitor does not make a purchase  

🔹 **Dataset Characteristics**
- ⚠️ Highly **imbalanced dataset** (most visitors do not purchase)
- 📉 Many sessions show low engagement
- 📈 Strong purchase signals appear only in highly engaged sessions
""")

# =====================
# FEATURE OVERVIEW
# =====================
st.subheader("🧩 Feature Groups")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    **🧑‍💻 User Behavior**
    - Administrative pages
    - Informational pages
    - Product-related pages
    - Time spent on each page
    """)

with col2:
    st.markdown("""
    **📉 Engagement Metrics**
    - Bounce Rates
    - Exit Rates
    - Page Values
    - Special Day indicator
    """)

with col3:
    st.markdown("""
    **🖥️ Technical & Contextual Info**
    - Browser
    - Operating System
    - Region
    - Traffic Type
    - Visitor Type
    """)

# =====================
# MACHINE LEARNING APPROACH
# =====================
st.subheader("🤖 Machine Learning Approach")

st.markdown("""
🔹 **Model**: Gradient Boosting  
🔹 **Imbalance Handling**: `smote`  
🔹 **Feature Engineering**: Custom features implemented inside a pipeline  

📌 The model is designed to be **realistic and conservative**, 
reflecting real-world business conditions where most visitors do not convert.
""")

# =====================
# CALL TO ACTION
# =====================
st.success(
    "👉 Use the sidebar to explore the EDA "
    "or try the interactive revenue prediction."
)

