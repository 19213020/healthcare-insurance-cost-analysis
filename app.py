import streamlit as st
import pandas as pd

#page settings
st.set_page_config(page_title="Healthcare Insurance Cost Analysis",
                 layout="wide")

#Dashboard title
st.title("Healthcare Insurance Cost Analysis")

st.write("This dashboard explores how recorded healthcare insurance charges vary by age, smoking status and region."#
         )

#load the cleaned dataset
df = pd.read_csv("insurance_cleaned.csv")

#Display dataset size
st.write("Number of records:", len(df))

#sidebar filters
st.sidebar.header("Filter the Data")

age_options = sorted(df['age_band'].dropna().unique())

selected_age = st.sidebar.multiselect("Select Age Group", options=age_options, default=age_options)
smoker_options = sorted(df['smoker'].dropna().unique())
selected_smoker = st.sidebar.multiselect("Select Smoking Status", options=smoker_options, default=smoker_options)
region_options = sorted(df["region"].dropna().unique())

selected_region = st.sidebar.multiselect(
    "Select Region",
    options=region_options,
    default=region_options
)

# Apply selected filters
df_filtered = df[
    (df["age_band"].isin(selected_age)) &
    (df["smoker"].isin(selected_smoker)) &
    (df["region"].isin(selected_region))
]

# Display filtered record count
st.write("Filtered records:", len(df_filtered))

# Display key figures
st.subheader("Key Insurance Cost Figures")

col1, col2, col3 = st.columns(3)

if not df_filtered.empty:
    col1.metric("Number of Individuals", len(df_filtered))

    col2.metric(
        "Average Charges",
        f"${df_filtered['charges'].mean():,.2f}"
    )

    col3.metric(
        "Median Charges",
        f"${df_filtered['charges'].median():,.2f}"
    )
else:
    st.warning("No records match your selected filters.")

    # Average charges by region
st.subheader("Average Insurance Charges by Region")

if not df_filtered.empty:
    region_charges = (
        df_filtered.groupby("region")["charges"]
        .mean()
        .reset_index()
    )

    st.bar_chart(
        region_charges,
        x="region",
        y="charges"
    )

    # Average charges by smoking status
st.subheader("Average Insurance Charges by Smoking Status")

if not df_filtered.empty:
    smoker_charges = (
        df_filtered.groupby("smoker")["charges"]
        .mean()
        .reset_index()
    )

    st.bar_chart(
        smoker_charges,
        x="smoker",
        y="charges"
    )

    # Average charges by age group
st.subheader("Average Insurance Charges by Age Group")

if not df_filtered.empty:
    age_charges = (
        df_filtered.groupby("age_band", observed=True)["charges"]
        .mean()
        .reset_index()
    )

    st.bar_chart(
        age_charges,
        x="age_band",
        y="charges"
    )

    # Display filtered data
st.subheader("Filtered Healthcare Insurance Records")

st.dataframe(
    df_filtered,
    use_container_width=True
)

# Dashboard notes
st.subheader("About This Dashboard")

st.write(
    "This dashboard uses cleaned healthcare insurance data "
    "to explore differences in recorded charges by age group, "
    "smoking status and region. The results show associations "
    "and should not be interpreted as proof of cause and effect."
)
