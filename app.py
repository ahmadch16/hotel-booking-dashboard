import streamlit as st
from filters import load_data, apply_filters
from charts import draw_charts

st.set_page_config(page_title="Hotel Booking Dashboard", layout="wide")
st.title("Hotel Booking Dashboard")
st.write("Explore hotel booking demand and cancellations from 2015 to 2017.")
st.caption("Use the sidebar to filter every metric and chart. Arrival dates are intended dates, including canceled bookings.")
data = load_data()
df = apply_filters(data)
if df.empty:
    st.warning("No bookings match these filters. Try a wider selection or reset.")
    st.stop()
a, b, c, d = st.columns(4)
a.metric("Bookings", f"{len(df):,}")
b.metric("Cancellation rate", f"{df['IsCanceled'].mean():.1%}")
c.metric("Average lead time", f"{df['LeadTime'].mean():.1f} days")
d.metric("Average daily rate", f"{df['ADR'].mean():.2f}")
st.caption("ADR is the recorded average daily rate, not revenue. Canceled bookings are included.")
draw_charts(df)
st.subheader("Filtered bookings")
st.dataframe(df[["Hotel", "ArrivalDate", "IsCanceled", "LeadTime", "MarketSegment", "Country", "Nights", "ADR"]], use_container_width=True)
st.caption("Source: Antonio, de Almeida and Nunes, Hotel booking demand datasets, Data in Brief (2019).")
