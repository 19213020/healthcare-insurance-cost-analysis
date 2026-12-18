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

st.subheader("Management Summary")

st.write(
    "The following summary describes the full cleaned dataset "
    "before any dashboard filters are applied."
)

st.markdown("""
The analysis shows that recorded healthcare insurance charges vary between different groups of individuals. One of the clearest differences is between smokers and non-smokers.

The average recorded charge for smokers was **$32,050.23**, compared with **$8,440.66** for non-smokers. This means that the average charge for smokers was approximately **3.8 times higher**. The box plot also shows a clear difference in the distribution of charges between these two groups.

Regional differences were also identified. The Southeast had the highest average recorded charge at **$14,735.41**, while the Southwest had the lowest at **$12,346.94**. This shows that average recorded charges vary across the four regions.

The overall distribution of charges was positively skewed. Most recorded charges were towards the lower end, with a smaller number of much higher charges. The median is therefore also useful when understanding typical charges, rather than relying only on the average.

### What This Means for Management

These findings could help the planning team understand how recorded charges differ across customer groups and regions. The results may help identify areas for further investigation and support future planning.

However, these findings show associations, not proof of cause and effect. The dataset does not provide all the information that might influence healthcare costs, and the analysis should not be used on its own to make decisions about individual customers.
""")
