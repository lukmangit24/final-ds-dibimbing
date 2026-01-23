import streamlit as st
import pandas as pd
import os
import joblib

# =====================
# LOAD MODEL & THRESHOLD
# =====================
@st.cache_resource
def load_model():
    return joblib.load("model/gradient_boosting_pipeline.pkl")


model = load_model()


st.title("🔮 Revenue Prediction")
st.write("Masukkan data sesi pengguna untuk memprediksi kemungkinan Revenue")

# =====================
# INPUT FEATURES
# =====================
st.subheader("📊 User Session Behavior")

Administrative = st.number_input("Administrative Pages", 0, 50, 1)
Administrative_Duration = st.number_input("Administrative Duration", 0.0, 5000.0, 50.0)

Informational = st.number_input("Informational Pages", 0, 50, 0)
Informational_Duration = st.number_input("Informational Duration", 0.0, 5000.0, 10.0)

ProductRelated = st.number_input("Product Related Pages", 0, 300, 10)
ProductRelated_Duration = st.number_input("Product Related Duration", 0.0, 10000.0, 300.0)

BounceRates = st.slider("Bounce Rates", 0.0, 1.0, 0.2)
ExitRates = st.slider("Exit Rates", 0.0, 1.0, 0.25)

PageValues = st.number_input("Page Values", 0.0, 500.0, 0.0)
SpecialDay = st.slider("Special Day", 0.0, 1.0, 0.0)

st.subheader("🖥️ Technical & Contextual Info")

OperatingSystems = st.selectbox("Operating Systems", [1,2,3,4,5,6,7,8])
Browser = st.selectbox("Browser", list(range(1,14)))
Region = st.selectbox("Region", list(range(1,10)))
TrafficType = st.selectbox("Traffic Type", list(range(1,21)))

Weekend = st.selectbox("Weekend", [0, 1])
VisitorType = st.selectbox(
    "Visitor Type",
    {
        "Returning Visitor": 1,
        "New Visitor": 0,
        "Other": 2
    }
)

VisitorType_value = VisitorType

# =====================
# BUILD INPUT DATAFRAME
# =====================
input_df = pd.DataFrame([{
    'Administrative': Administrative,
    'Administrative_Duration': Administrative_Duration,
    'Informational': Informational,
    'Informational_Duration': Informational_Duration,
    'ProductRelated': ProductRelated,
    'ProductRelated_Duration': ProductRelated_Duration,
    'BounceRates': BounceRates,
    'ExitRates': ExitRates,
    'PageValues': PageValues,
    'SpecialDay': SpecialDay,
    'OperatingSystems': OperatingSystems,
    'Browser': Browser,
    'Region': Region,
    'TrafficType': TrafficType,
    'Weekend': Weekend,
    'VisitorType': VisitorType_value
}])

# PAKSA URUTAN SESUAI TRAINING
input_df = input_df[model.feature_names_in_]

# =====================
# PREDICTION
# =====================
if st.button("📊 Predict Revenue"):
    prediction = model.predict(input_df)[0]
    prob = model.predict_proba(input_df)[0][1]

    if prediction == 1:
        st.success(f"✅ **Berpotensi Revenue**\n\nProbabilitas: **{prob:.2%}**")
    else:
        st.warning(f"❌ **Tidak Berpotensi Revenue**\n\nProbabilitas: **{prob:.2%}**")


