import streamlit as st
import pandas as pd

st.set_page_config(page_title="Lead Scoring Dashboard", layout="wide")

st.title("Lead Generation & Scoring Dashboard")
st.write("Prioritized leads for 3D in vitro model adoption")

df = pd.read_csv("Company_Data.csv")

def score(row):
    score = 0
    if any(word in row["Title"].lower() for word in ["toxicology", "safety", "preclinical"]):
        score += 30

    if row["Company_Funded"] == "Yes":
        score += 20

    if row["Published_Recent_Paper"] == "Yes":
        score += 40

    if row["Uses_InVitro"] == "Yes":
        score += 15

    if row["In_Biotech_Hub"] == "Yes":
        score += 10

    return min(score, 100)

df["Propensity_Score"] = df.apply(score, axis=1)
# df.head()

df = df.sort_values(by="Propensity_Score", ascending=False).reset_index(drop=True)
st.sidebar.header("Filters")
min_score = st.sidebar.slider("Minimum Propensity Score", 0, 100, 50)

location_filter = st.sidebar.multiselect("Select Location", options=df["Location"].unique(), default=df["Location"].unique())

filtered_df = df[(df["Propensity_Score"] >= min_score) & (df["Location"].isin(location_filter))]

st.subheader("Ranked Leads")

st.dataframe(filtered_df[["Name","Title","Company","Location","HQ_Location","Propensity_Score"]],use_container_width=True)

st.download_button(label="Download CSV",data=filtered_df.to_csv(index=False),file_name="ranked_leads.csv",mime="text/csv")
