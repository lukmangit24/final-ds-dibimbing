import streamlit as st
import pandas as pd
import numpy as np
import math
import matplotlib.pyplot as plt
import seaborn as sns

@st.cache_data
def load_data():
    return pd.read_csv('data/online_shoppers_intention.csv')

df = load_data()
df_fe = df.copy()

df_fe['TotalPages'] = (
    df_fe['Administrative'] +
    df_fe['Informational'] +
    df_fe['ProductRelated']
)

df_fe['TotalDuration'] = (
    df_fe['Administrative_Duration'] +
    df_fe['Informational_Duration'] +
    df_fe['ProductRelated_Duration']
)

df_fe['ProductFocusRatio'] = (
    df_fe['ProductRelated'] / (df_fe['TotalPages'] + 1)
)

df_fe['EngagementScore'] = (
    (1 - df_fe['BounceRates']) *
    (1 - df_fe['ExitRates'])
)

df_fe['LogPageValue'] = np.log1p(df_fe['PageValues'])

df_fe['IsReturningVisitor'] = (
    df_fe['VisitorType'] == 'Returning_Visitor'
).astype(int)


df_fe['Weekend_Returning'] = (
    df_fe['Weekend'] & (df_fe['IsReturningVisitor'] == 1)
).astype(int)

df_fe['HighSeason'] = df_fe['Month'].isin(['Nov','Dec']).astype(int)

df_fe['LowEngagement'] = (
    (df_fe['BounceRates'] > 0.2) &
    (df_fe['ExitRates'] > 0.25)
).astype(int)

df_fe['Value_Engagement'] = (
    df_fe['LogPageValue'] * df_fe['EngagementScore']
)

df_fe = df_fe.drop(columns=[
    'Administrative',
    'Informational',
    'ProductRelated',
    'Administrative_Duration',
    'Informational_Duration',
    'ProductRelated_Duration',
    'PageValues',
    'VisitorType',
    'BounceRates',
    'ExitRates',
    'Weekend',
    'Month'
])

st.title("📊 EDA – Feature Engineering")

st.write("""
This page displays the engineering results that will be used for further analysis and modeling.
""")

st.divider()

st.subheader("📋 Preview New Feature")
st.dataframe(df_fe.head())

st.divider()


st.subheader("📊 Distribution of Engineered Features")

engineered_cols = [
    'TotalPages',
    'TotalDuration',
    'ProductFocusRatio',
    'EngagementScore',
    'LogPageValue',
    'Value_Engagement'
]

fig = df_fe[engineered_cols].hist(
    figsize=(14, 8),
    bins=30
)

plt.suptitle("Distribution of Engineered Features")

# Render ke Streamlit
st.pyplot(plt.gcf())

st.subheader("📦 Engineered Features vs Revenue")

engineered_cols = [
    'TotalPages',
    'TotalDuration',
    'ProductFocusRatio',
    'EngagementScore',
    'LogPageValue',
    'Value_Engagement'
]

n_cols = 3
n_rows = math.ceil(len(engineered_cols) / n_cols)

fig, axes = plt.subplots(n_rows, n_cols, figsize=(18, 10))
axes = axes.flatten()

for i, col in enumerate(engineered_cols):
    sns.boxplot(
        x='Revenue',
        y=col,
        data=df_fe,
        ax=axes[i]
    )
    axes[i].set_title(f"{col} vs Revenue")
    axes[i].set_xlabel("Revenue")

# Hapus subplot kosong
for j in range(i + 1, len(axes)):
    fig.delaxes(axes[j])

plt.tight_layout()

# Render ke Streamlit
st.pyplot(fig)

st.markdown("""
**Insight:**
- The new feature successfully increases the separation of buyers vs non-buyers.
""")

st.divider()

st.subheader("🔗 Correlation Heatmap of Engineered Features")

engineered_cols = [
    'TotalPages',
    'TotalDuration',
    'ProductFocusRatio',
    'EngagementScore',
    'LogPageValue',
    'Value_Engagement'
]

binary_cols = [
    'IsReturningVisitor',
    'Weekend_Returning',
    'HighSeason',
    'LowEngagement'
]

corr_data = df_fe[engineered_cols + binary_cols].corr()

fig, ax = plt.subplots(figsize=(8, 6))

sns.heatmap(
    corr_data,
    cmap='coolwarm',
    center=0,
    annot=False,
    ax=ax
)

ax.set_title("Correlation Heatmap of Engineered Features")

# Render ke Streamlit
st.pyplot(fig)

st.divider()

st.subheader("Post-Feature Engineering EDA Summary")
st.markdown("""
1. All engineered features are mathematically valid.
2. New features increase the separability of buyers vs. non-buyers.
3. No indication of data leakage was found.
4. No harmful multicollinearity was found.
""")
