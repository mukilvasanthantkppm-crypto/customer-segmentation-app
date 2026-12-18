import pandas as pd
import plotly.express as px
import streamlit as st
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

st.set_page_config(page_title="Customer Segmentation", page_icon="👥", layout="wide")
st.title("👥 Customer Segmentation using K-Means")
st.caption("Group customers by behavior and demographics with scikit-learn, then explore the segments.")


@st.cache_data
def load(file):
    df = pd.read_csv(file)
    return df.rename(columns={"Annual Income (k$)": "Income", "Spending Score (1-100)": "SpendingScore"})


up = st.sidebar.file_uploader("Upload your own CSV (optional)", type="csv")
df = load(up if up else "Mall_Customers.csv")

st.header("1. Data preview")
c1, c2, c3 = st.columns(3)
c1.metric("Customers", len(df))
c2.metric("Columns", df.shape[1])
c3.metric("Missing values", int(df.isnull().sum().sum()))
st.dataframe(df.head(10), width="stretch")

num_cols = df.select_dtypes("number").columns.drop("CustomerID", errors="ignore").tolist()
st.sidebar.header("Settings")
default = [c for c in ["Income", "SpendingScore"] if c in num_cols] or num_cols[:2]
feats = st.sidebar.multiselect("Features to cluster on", num_cols, default=default)
k = st.sidebar.slider("Number of clusters (k)", 2, 10, 5)
scale = st.sidebar.checkbox("Standardize features", value=False)
if len(feats) < 2:
    st.warning("Select at least 2 features in the sidebar.")
    st.stop()

X = df[feats]
Xm = StandardScaler().fit_transform(X) if scale else X.values

st.header("2. Choose the number of clusters")
ks = list(range(2, 11))
inertia = [KMeans(i, n_init=10, random_state=42).fit(Xm).inertia_ for i in ks]
sil = [silhouette_score(Xm, KMeans(i, n_init=10, random_state=42).fit_predict(Xm)) for i in ks]
a, b = st.columns(2)
a.plotly_chart(px.line(x=ks, y=inertia, markers=True, title="Elbow method", labels={"x": "k", "y": "Inertia"}), width="stretch")
b.plotly_chart(px.line(x=ks, y=sil, markers=True, title="Silhouette score", labels={"x": "k", "y": "Score"}), width="stretch")
st.info(f"Best silhouette score is at k = {ks[sil.index(max(sil))]}.")

st.header("3. Segments")
km = KMeans(k, n_init=10, random_state=42).fit(Xm)
df["Segment"] = ("Segment " + (km.labels_ + 1).astype(str))
x_axis = st.selectbox("X axis", feats, index=0)
y_axis = st.selectbox("Y axis", feats, index=1)
st.plotly_chart(px.scatter(df, x=x_axis, y=y_axis, color="Segment", hover_data=df.columns.tolist(), title="Customer segments"), width="stretch")

st.header("4. Segment profiles")
prof = df.groupby("Segment")[num_cols].mean().round(1)
prof.insert(0, "Customers", df["Segment"].value_counts())
st.dataframe(prof, width="stretch")
d, e = st.columns(2)
d.plotly_chart(px.pie(df, names="Segment", title="Segment share"), width="stretch")
metric = e.selectbox("Compare segments by", num_cols, index=min(2, len(num_cols) - 1))
e.plotly_chart(px.bar(prof.reset_index(), x="Segment", y=metric, color="Segment", title=f"Average {metric}"), width="stretch")
if "Genre" in df.columns or "Gender" in df.columns:
    g = "Genre" if "Genre" in df.columns else "Gender"
    st.plotly_chart(px.histogram(df, x="Segment", color=g, barmode="group", title="Gender by segment"), width="stretch")

st.header("5. Download")
st.download_button("Download segmented data (CSV)", df.to_csv(index=False).encode(), "customer_segments.csv", "text/csv")
