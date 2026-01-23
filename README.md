# 🛒 Online Shoppers Revenue Prediction (Streamlit App)

Aplikasi ini memprediksi **potensi Revenue (pembelian)** dari sesi pengunjung website e-commerce menggunakan **Machine Learning (SVM)** dan **Streamlit**.

Project ini dibuat sebagai **portfolio Data Science / Machine Learning**, mencakup:
- Exploratory Data Analysis (EDA)
- Feature Engineering
- Handling Imbalanced Data
- Machine Learning Pipeline
- Model Deployment dengan Streamlit

---

## 🚀 Demo Aplikasi
Aplikasi memungkinkan user memasukkan data perilaku pengunjung seperti:
- Jumlah halaman yang dikunjungi
- Durasi browsing
- Bounce Rate & Exit Rate
- Page Value
- Tipe pengunjung (Returning / New)
- Informasi teknis (Browser, OS, Traffic Type)

Lalu aplikasi akan menampilkan:
- **Probabilitas Revenue**
- **Keputusan akhir berdasarkan threshold tuning**

---

## 📊 Dataset
Dataset yang digunakan adalah **Online Shoppers Purchasing Intention Dataset**, yang berisi data sesi pengunjung website e-commerce.

**Target:**
- `Revenue`  
  - `1` → Berpotensi membeli  
  - `0` → Tidak berpotensi membeli  

Dataset ini **imbalanced** (mayoritas pengunjung tidak membeli).

---

## 🧠 Machine Learning Approach

### Model
- **Support Vector Machine (SVM)**
- `class_weight="balanced"` untuk menangani imbalance
- Probabilitas menggunakan **Platt Scaling**

### Feature Engineering
Dilakukan menggunakan `FunctionTransformer` dalam pipeline, antara lain:
- `TotalPages`
- `TotalDuration`
- `ProductFocusRatio`
- `LowEngagement`
- `ReturningVisitor`
- `Weekend_Returning`

### Threshold Tuning
- Threshold **tidak menggunakan default 0.5**
- Threshold ditentukan berdasarkan evaluasi model (ROC / F1)
- Threshold disimpan terpisah dan digunakan saat inference

---

## 🧩 Arsitektur Project

```text
final-ds-dibimbing/
│
├── app.py
├── feature_engineering.py
├── requirements.txt
├── README.md
│
├── model/
│   ├── svm_pipeline.pkl
│   └── threshold.txt
│
├── data/
│   └── online_shoppers_intention.csv
│
└── pages/
    ├── 1_About_Me.py
    ├── 2_EDA.py
    ├── 3_Revenue_Prediction.py
    └── 4_Contact.py
