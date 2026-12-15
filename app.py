"""Five-page Streamlit business intelligence application."""
import streamlit as st
import pandas as pd
from data_loader import load_data, load_frames
from analysis import product_metrics, summarize
from charts import product_bar, revenue_donut, growth_chart, country_map, country_bar

st.set_page_config(page_title="Roblox UGC | Business Analytics", page_icon="📊", layout="wide")
st.markdown("""<style>
.block-container {max-width:1280px; padding-top:2rem;}
[data-testid="stMetric"] {background:#151D32;border:1px solid #273451;border-radius:14px;padding:18px;}
[data-testid="stMetricValue"] {font-weight:700;}
h1,h2,h3 {letter-spacing:-.02em;}
</style>""", unsafe_allow_html=True)

try:
    overview, products, countries = load_data()
    _, _, country_df = load_frames()
except (ValueError, KeyError, OSError) as error:
    st.error(f"Data validation failed: {error}")
    st.stop()
metrics = summarize(overview, products, countries)
df = pd.DataFrame(product_metrics(overview, products))
st.sidebar.title("UGC Analytics")
page = st.sidebar.radio("Navigation", ["Business Overview","Product Analytics","Global Market Analysis","Business Insights","Data Science & Programming"])
st.sidebar.caption("TCAS70 · Data Science & Innovation")
st.sidebar.markdown("**Source coverage**")
st.sidebar.progress(len(products)/overview["listed_products"], text=f"{len(products)} / {overview['listed_products']} individual products documented")
st.sidebar.caption("Source: Roblox Creator Analytics · manually verified screenshots")
st.title(page)
st.caption("Roblox UGC Business Analytics · Descriptive analysis · Screenshot snapshot")
st.warning("Date limitation: selector shows Last 90 days; text says 11/6/2026–12/14/2026 while axis shows Sep–Dec. Exact window unverified. No daily data reconstructed.")

if page == "Business Overview":
    cards = st.columns(3)
    cards[0].metric("Total revenue · Robux", f"{overview['total_revenue']:,}", f"{overview['revenue_change_pct']:+.1f}%")
    cards[1].metric("Total sales · units", f"{overview['total_sales']:,}", f"{overview['sales_change_pct']:+.1f}%")
    cards[2].metric("Listed products", overview["listed_products"])
    cards = st.columns(3)
    cards[0].metric("Best-selling product", overview["best_selling_product"])
    cards[1].metric("Community visits", f"{overview['community_visits']:,}", f"{overview['community_visits_change_pct']:+.1f}%")
    cards[2].metric("Unique visitors", f"{overview['unique_community_visitors']:,}", f"{overview['unique_visitors_change_pct']:+.1f}%")
    left,right = st.columns(2)
    left.plotly_chart(revenue_donut(overview,products),use_container_width=True)
    right.plotly_chart(product_bar(df,"units_sold","Sales ranking | 10 visible products","Units sold"),use_container_width=True)
    st.metric("Average revenue per sale", f"{metrics['avg_revenue_per_sale']:.2f} Robux")
    st.info(f"{metrics['unknown_products']} products have no individual rows in the screenshots. Residual: {metrics['other_revenue']:,} Robux and {metrics['other_sales']:,} units; no allocation attempted.")

elif page == "Product Analytics":
    st.caption("Rankings are limited to the 10 visible rows (source table sorted by revenue).")
    left,right=st.columns(2)
    left.plotly_chart(product_bar(df,"units_sold","Top sales | visible rows","Units sold"),use_container_width=True)
    right.plotly_chart(product_bar(df,"revenue_robux","Top revenue | visible rows","Robux"),use_container_width=True)
    left,right=st.columns(2)
    left.plotly_chart(revenue_donut(overview,products),use_container_width=True)
    right.plotly_chart(growth_chart(df),use_container_width=True)
    st.plotly_chart(product_bar(df,"avg_revenue_per_sale","Average revenue per unit | visible products","Robux per unit"),use_container_width=True)
    st.subheader("Compare products")
    selected=st.multiselect("Select products",df["product"].tolist(),default=df["product"].tolist())
    sort=st.selectbox("Sort by",["revenue_robux","units_sold","sales_growth_pct","avg_revenue_per_sale","revenue_share_pct"])
    filtered=df[df["product"].isin(selected)].sort_values(sort,ascending=False)
    st.dataframe(filtered[["product","units_sold","revenue_robux","sales_growth_pct","revenue_growth_pct","revenue_share_pct","avg_revenue_per_sale","growth_rank"]].round(2),hide_index=True,use_container_width=True)
    st.download_button("Download selected comparison CSV",filtered.to_csv(index=False).encode("utf-8"),"product_comparison.csv","text/csv")

elif page == "Global Market Analysis":
    st.info("Miku product only. The Country panel does not identify the exact measure; shares are not interpreted as revenue or buyer counts. Unlisted countries are not zero.")
    col=st.columns(3)
    col[0].metric("United States",f"{country_df.loc[country_df.iso3=='USA','percentage'].iloc[0]:.1f}%")
    col[1].metric("Top 3 reported countries",f"{metrics['top3_country_share']:.1f}%")
    col[2].metric("Other countries (residual)",f"≈{metrics['other_country_share']:.1f}%")
    st.plotly_chart(country_map(country_df),use_container_width=True)
    st.caption("Grey/uncolored countries = unavailable individual percentage, not zero. Korea mapped to ISO KOR as a geographic convention.")
    st.plotly_chart(country_bar(country_df),use_container_width=True)

elif page == "Business Insights":
    st.subheader("Verified findings")
    st.markdown(f"""
- Miku is the reported leading item: **{metrics['miku_revenue_share']:.2f}%** of total reported revenue; its sales fell 34.9%.
- The top three visible revenue products contribute **{metrics['top3_revenue_share']:.2f}%** of business revenue. Concentration is a risk indicator, not a causal explanation.
- Mejiro McQueen Hair (+381.3%) and Tokai Teio Hair (+377.9%) lead visible sales growth; Miku, Furina and Manhattan Cafe decline.
- Total revenue fell 17.3% and sales fell 16.4% in the platform's reported comparison.
- United States, Mexico and Brazil account for **{metrics['top3_country_share']:.1f}%** of Miku's reported country distribution.
""")
    st.subheader("Business hypotheses to test")
    st.markdown("""
- Develop original, rights-cleared styles in the categories showing growth; compare launches with a consistent observation window.
- Diversify beyond Miku; track concentration and revenue per sale across future verified exports.
- Test English, Spanish and Portuguese localization with matched campaigns. Country share is not evidence of purchasing power or causation.
- Collect impressions, conversion rate, product prices and costs before evaluating marketing effectiveness or profit.
""")
    st.caption("No buyer-level data, causal inference, profit estimate or forecast.")

else:
    st.subheader("From screenshots to insight")
    st.markdown("1. **Collection:** Manual transcription and visual verification.\n2. **Cleaning:** Reject blanks, duplicates and invalid numbers.\n3. **Processing:** Calculate shares and averages with explicit denominators.\n4. **Visualization:** Plotly interactive charts; Matplotlib print exports.\n5. **Decision:** Form testable business hypotheses, not predictions.")
    st.code('import pandas as pd\n\ndf = pd.read_csv("data/product_sales.csv")\n# Total reported business revenue, not only visible rows\ntotal = 121479\ndf["revenue_share_pct"] = df["revenue_robux"] / total * 100\nprint(df.sort_values("revenue_share_pct", ascending=False))',language="python")
    st.write("read_csv() creates a DataFrame. Division by the full business total yields each item's contribution. sort_values() orders products.")
    st.write("NumPy sums the reported country percentages; the remaining share is approximate because the published values are rounded.")
    st.code("average = 121479 / 6874  # 17.67 Robux per unit",language="python")
    st.info("AI assisted transcription checking, programming and documentation. The applicant should reproduce the calculations, complete the exercises and explain the code honestly.")

st.divider()
st.caption("Verified screenshot data only · No private credentials · No unidentified product estimates · Not an official Roblox application")


