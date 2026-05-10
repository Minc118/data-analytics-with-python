
import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Car Repair Parts Consumption · Summary & Forecast", layout="wide")
st.title("🚗 Car Repair Parts Consumption · Summary & Forecast Dashboard")
st.caption("Data: final_data_group_06.csv · Using columns: Gemeinden, Fehlerhaft_Datum, Broken_component")

DATA_PATH = "final_data_group_06.csv"
YEARS_HISTORY = [2014, 2015, 2016]
FORECAST_YEAR = 2017

# ---------- Load Data ----------
@st.cache_data(show_spinner=False)
def load_data(path: str) -> pd.DataFrame:
    df = pd.read_csv(path, usecols=["Gemeinden", "Fehlerhaft_Datum", "Broken_component"], low_memory=False)
    # Parse date -> year
    df["Fehlerhaft_Datum"] = pd.to_datetime(df["Fehlerhaft_Datum"], errors="coerce")
    df["year"] = df["Fehlerhaft_Datum"].dt.year

    # Split multiple components separated by commas -> expand rows
    df["Broken_component"] = (
        df["Broken_component"]
        .astype(str)
        .fillna("")
        .str.split(",")
    )
    df = df.explode("Broken_component")
    df["Broken_component"] = df["Broken_component"].astype(str).str.strip()
    df = df[df["Broken_component"] != ""]
    return df

# ---------- Summarize ----------
def summarize_counts(df_hist: pd.DataFrame) -> pd.DataFrame:
    g = (
        df_hist
        .groupby(["Gemeinden", "Broken_component", "year"])
        .size()
        .reset_index(name="count")
    )
    return g

# ---------- Forecast ----------
def make_forecast(g_counts: pd.DataFrame, method: str = "Average") -> pd.DataFrame:
    pivot = g_counts.pivot_table(
        index=["Gemeinden", "Broken_component"],
        columns="year",
        values="count",
        aggfunc="sum",
        fill_value=0,
    )

    # Ensure 2014/2015/2016 exist
    for y in YEARS_HISTORY:
        if y not in pivot.columns:
            pivot[y] = 0
    pivot = pivot[sorted([y for y in YEARS_HISTORY if y in pivot.columns])]

    if method == "Linear Trend":
        years = np.array(YEARS_HISTORY)
        def lintrend(row):
            y = row.values.astype(float)
            # Least squares fit: y = a*x + b
            a, b = np.polyfit(years, y, 1)
            pred = a * FORECAST_YEAR + b
            return max(0.0, float(pred))
        pred = pivot.apply(lintrend, axis=1)
    else:
        # Three-year average
        pred = pivot.mean(axis=1)

    forecast = pred.round().astype(int).rename("forecast_2017").to_frame().reset_index()
    return forecast, pivot.reset_index()

# ---------- Sidebar Options ----------
with st.sidebar:
    st.header("Options")
    data_src = st.text_input("CSV Path", value=DATA_PATH)
    method = st.radio("Forecast Method", ["Average", "Linear Trend"], index=0)
    st.caption("Note: Broken_component supports multiple items separated by commas; date is parsed into year.")

# ---------- Load Data ----------
try:
    df_raw = load_data(data_src)
except Exception as e:
    st.error(f"Failed to load data: {e}")
    st.stop()

# Only keep 2014–2016
df_hist = df_raw[df_raw["year"].isin(YEARS_HISTORY)].copy()

# ---------- Top Metrics ----------
c1, c2, c3, c4 = st.columns(4)
c1.metric("Records (2014–2016)", f"{len(df_hist):,}")
c2.metric("Number of Cities", f"{df_hist['Gemeinden'].nunique()}")
c3.metric("Number of Parts", f"{df_hist['Broken_component'].nunique()}")
c4.metric("Years for Forecast", "2014–2016")

# ---------- Filters ----------
all_cities = sorted(df_hist["Gemeinden"].dropna().unique().tolist())
all_parts = sorted(df_hist["Broken_component"].dropna().unique().tolist())

with st.sidebar:
    sel_cities = st.multiselect("Select Cities (empty = all)", options=all_cities)
    sel_parts = st.multiselect("Select Parts (empty = all)", options=all_parts)

mask = (
    ((df_hist["Gemeinden"].isin(sel_cities)) if sel_cities else True) &
    ((df_hist["Broken_component"].isin(sel_parts)) if sel_parts else True)
)
df_hist_f = df_hist[mask].copy()

# ---------- Summary Table ----------
st.subheader("📊 Historical Consumption (2014–2016)")
g_counts = summarize_counts(df_hist_f)

if g_counts.empty:
    st.info("No data under current filters. Please adjust city or part selection.")
else:
    pivot_year = g_counts.pivot_table(
        index=["Gemeinden", "Broken_component"],
        columns="year",
        values="count",
        aggfunc="sum",
        fill_value=0,
    )
    st.dataframe(pivot_year, use_container_width=True)

    st.markdown("**Total by Year (all cities/parts)**")
    chart_all = g_counts.groupby("year")["count"].sum().reindex(YEARS_HISTORY, fill_value=0)
    st.bar_chart(chart_all)

# ---------- Forecast ----------
st.subheader("🔮 Forecast for 2017 (by City × Part)")
forecast, pivot_for_ref = make_forecast(g_counts, method=method)

if forecast.empty:
    st.info("No data available for forecasting.")
else:
    st.dataframe(
        forecast.sort_values(["Gemeinden", "Broken_component"]).reset_index(drop=True),
        use_container_width=True
    )

    # City-level summary
    st.markdown("**2017 Total by City (all parts combined)**")
    city_sum = (
        forecast.groupby("Gemeinden")["forecast_2017"]
        .sum()
        .sort_values(ascending=False)
        .reset_index()
    )
    st.dataframe(city_sum, use_container_width=True)

    # Download buttons
    def download_button(df: pd.DataFrame, label: str, filename: str):
        csv = df.to_csv(index=False).encode("utf-8")
        st.download_button(label, data=csv, file_name=filename, mime="text/csv")

    st.markdown("**Download Results**")
    download_button(forecast, "Download · 2017 Forecast Detail (CSV)", "forecast_2017_by_city_component.csv")
    download_button(city_sum, "Download · 2017 City Totals (CSV)", "forecast_2017_city_total.csv")
    # Also export the historical pivot table
    hist_table = pivot_for_ref.rename(columns={2014:"y2014", 2015:"y2015", 2016:"y2016"})
    download_button(hist_table, "Download · Historical Pivot 2014–2016 (CSV)", "history_2014_2016_pivot.csv")

st.caption("© Simplified version: uses 2014–2016 average for 2017 forecast; you can switch to linear trend. Broken_component supports comma-separated values.")







