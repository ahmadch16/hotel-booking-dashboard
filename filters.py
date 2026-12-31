from pathlib import Path
import pandas as pd
import streamlit as st

@st.cache_data
def load_data():
    folder = Path(__file__).parent / "data"
    resort = pd.read_csv(folder / "H1.csv", skipinitialspace=True).assign(Hotel="Resort hotel")
    city = pd.read_csv(folder / "H2.csv", skipinitialspace=True).assign(Hotel="City hotel")
    data = pd.concat([resort, city], ignore_index=True)
    for col in data.select_dtypes(include="object").columns:
        data[col] = data[col].str.strip().replace("NULL", pd.NA)
    dates = data["ArrivalDateYear"].astype(str) + "-" + data["ArrivalDateMonth"] + "-" + data["ArrivalDateDayOfMonth"].astype(str)
    data["ArrivalDate"] = pd.to_datetime(dates, format="%Y-%B-%d", errors="coerce")
    data["Nights"] = data["StaysInWeekendNights"] + data["StaysInWeekNights"]
    data["Country"] = data["Country"].fillna("Unknown")
    return (data)

def apply_filters(data):
    st.sidebar.header("Filters")
    start = data["ArrivalDate"].min().date()
    end = data["ArrivalDate"].max().date()
    if st.sidebar.button("Reset filters"):
        st.session_state["dates"] = (start, end)
        st.session_state["hotel"] = "All"
        st.session_state["segment"] = []
        st.session_state["lead"] = (0, int(data["LeadTime"].max()))
        st.session_state["country"] = ""
    dates = st.sidebar.date_input("Arrival dates", (start, end), min_value=start, max_value=end, key="dates")
    hotel = st.sidebar.selectbox("Hotel", ["All", "Resort hotel", "City hotel"], key="hotel")
    segments = st.sidebar.multiselect("Market segment", sorted(data["MarketSegment"].dropna().unique()), key="segment")
    lead_max = int(data["LeadTime"].max())
    lead = st.sidebar.slider("Lead time (days)", 0, lead_max, (0, lead_max), key="lead")
    country = st.sidebar.text_input("Country code search", key="country").strip()
    result = data[data["LeadTime"].between(*lead)].copy()
    if len(dates) == 2:
        result = result[result["ArrivalDate"].between(pd.Timestamp(dates[0]), pd.Timestamp(dates[1]))]
    if hotel != "All":
        result = result[result["Hotel"] == hotel]
    if segments:
        result = result[result["MarketSegment"].isin(segments)]
    if country:
        result = result[result["Country"].str.contains(country, case=False, regex=False, na=False)]
    return (result)
    