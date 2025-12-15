import streamlit as st
import pandas as pd

st.set_page_config(page_title="Sales Analytics Dashboard", layout="wide")

st.title("Sales Analytics Dashboard")
st.caption("Data source: Snowflake (integration pending)")

# for now this is just sample data, will replace with snowflake later
data = pd.DataFrame({
    "CUSTOMER_NAME": ["Riya", "Aarav", "Karan"],
    "TOTAL_SALES": [3500, 1500, 800]
})


with st.sidebar:
    st.header("Filters")
    customer = st.selectbox("Select Customer", ["All"] + data["CUSTOMER_NAME"].tolist())
    date_range = st.date_input("Select Date Range")

st.success("Report generated successfully")

st.subheader("Total Sales per Customer")
st.dataframe(data, use_container_width=True)

st.bar_chart(data.set_index("CUSTOMER_NAME"))

st.markdown("---")
st.subheader("Ask a Question (Snowflake integration coming next)")
st.text_input("Example: Which customer has the highest sales?")
