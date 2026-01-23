import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.title("📊 Exploratory Data Analysis")

@st.cache_data
def load_data():
    return pd.read_csv('data/online_shoppers_intention.csv')

df = load_data()

st.subheader("Dataset Overview")
st.dataframe(df.head())

st.write(f"Total rows: **{df.shape[0]}**, Total columns: **{df.shape[1]}**")

st.divider()

st.subheader("Revenue Distribution")
fig, ax = plt.subplots()
sns.countplot(x='Revenue', data=df, ax=ax)
ax.set_title("Purchase Distribution")
st.pyplot(fig)

st.markdown("""
**Insight:**
- Dataset is highly imbalanced
- Only ~15% sessions result in purchase
""")

st.divider()

st.subheader("Page Value vs Revenue")
fig, ax = plt.subplots()
sns.boxplot(x='Revenue', y='PageValues', data=df, ax=ax)
st.pyplot(fig)

st.markdown("""
**Insight:**
- Higher PageValues strongly correlates with purchase
""")

st.divider()

st.subheader("BounceRates, ExitRates vs Revenue")
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

sns.boxplot(x='Revenue', y='BounceRates', data=df, ax=axes[0])
axes[0].set_title("BounceRates vs Revenue")

sns.boxplot(x='Revenue', y='ExitRates', data=df, ax=axes[1])
axes[1].set_title("ExitRates vs Revenue")

st.pyplot(fig)

st.markdown("""
**Insight:**
- Non-buyers have significantly higher bounce and exit rates.
- Bounce rates and exit rates are highly correlated → indicating low engagement.
""")

st.divider()

st.subheader("Correlation & Multicollinearity")
fig, ax = plt.subplots()
num_cols = df.select_dtypes(include=['int64','float64']).columns
sns.heatmap(df[num_cols].corr(), cmap='coolwarm', center=0)
st.pyplot(fig)

st.markdown("""
**Insight:**
- Bounce Rates and Exit Rates are highly correlated.
- Some page count features are also redundant.
""")

st.divider()

st.subheader("📦 Page Interaction vs Revenue")

features = ['Administrative', 'Informational', 'ProductRelated']

fig, axes = plt.subplots(1, 3, figsize=(18, 5))

for ax, col in zip(axes, features):
    sns.boxplot(
        x='Revenue',
        y=col,
        data=df,
        ax=ax
    )
    ax.set_title(f"{col} vs Revenue")
    ax.set_xlabel("Revenue")

plt.tight_layout()

# Render ke Streamlit
st.pyplot(fig)

st.markdown("""
**Insight:**
- Buyers open more Product-Related pages.
- Administrative and Informational pages have less influence on purchases.
""")

st.divider()

st.subheader("Duration vs Revenue")
duration_cols = [
    'Administrative_Duration',
    'Informational_Duration',
    'ProductRelated_Duration'
]
fig, axes = plt.subplots(1, 3, figsize=(18, 5))
for ax, col in zip(axes, duration_cols):
    sns.boxplot(
        x='Revenue',
        y=col,
        data=df,
        ax=ax
    )
    ax.set_title(f"{col} vs Revenue")


st.pyplot(fig)

st.markdown("""
**Insight:**
- Buyers spend significantly more time, especially on product pages.
- Duration is more discriminatory than page count.
""")

st.divider()

st.subheader("👥 Visitor Type vs Conversion Rate")

visitor_conv = pd.crosstab(
    df['VisitorType'],
    df['Revenue'],
    normalize='index'
) * 100

fig, ax = plt.subplots(figsize=(8, 5))
visitor_conv.plot(kind='bar', stacked=True, ax=ax)

ax.set_ylabel("Percentage (%)")
ax.set_xlabel("Visitor Type")
ax.set_title("Visitor Type vs Revenue")
ax.legend(title="Revenue", labels=["No Purchase", "Purchase"])

st.pyplot(fig)

st.markdown("""
**Insight:**
- Returning Visitors have the highest conversion rate.
- New Visitors dominate traffic but conversion rates are low.
""")

st.divider()

st.subheader("📅 Month vs Revenue")

month_order = ['Jan','Feb','Mar','Apr','May','June','Jul','Aug','Sep','Oct','Nov','Dec']

fig, ax = plt.subplots(figsize=(10, 5))

sns.countplot(
    x='Month',
    hue='Revenue',
    data=df,
    order=month_order,
    ax=ax
)

ax.set_title("Month vs Revenue")
ax.set_xlabel("Month")
ax.set_ylabel("Number of Sessions")
ax.tick_params(axis='x', rotation=45)
ax.legend(title="Revenue", labels=["No Purchase", "Purchase"])

st.pyplot(fig)

st.markdown("""
**Insight:**
- Conversions increased significantly in November and December.
- There was a strong seasonal effect.
""")

st.divider()
st.markdown("""
**Executive EDA Summary:**
1. Low conversion rate → huge optimization opportunity
2. Page value is the strongest purchasing signal
3. Engagement duration is more important than page count
4. Product-focused behavior drives conversions
5. Returning visitors are the most valuable
6. Q4 seasonality is very significant
7. Bounce and exit rates are early churn signals
""")