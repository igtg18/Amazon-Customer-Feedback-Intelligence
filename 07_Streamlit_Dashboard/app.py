import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Amazon Customer Feedback Intelligence", page_icon="📊", layout="wide")

st.markdown("""
<style>
.stApp{background:#F4F7FB;color:#172B4D}
.block-container{max-width:1500px;padding-top:1.3rem}
h1,h2,h3{color:#153454}
[data-testid="stMetric"]{background:white;border:1px solid #E3EAF2;border-radius:14px;padding:16px}
[data-testid="stSidebar"]{background:#EAF0F7}
.hero{background:linear-gradient(115deg,#153454,#1F5A82);padding:24px 28px;border-radius:18px;color:white;margin-bottom:18px}
.hero h1{color:white;margin:0}.hero p{color:#DCEAF5;margin:5px 0 0}
/* Keep the chat launcher fixed in the lower-right corner on every page. */
div[data-testid="stPopover"]{position:fixed!important;right:28px!important;bottom:24px!important;z-index:999999!important;width:auto!important}
div[data-testid="stPopover"] > button{border-radius:28px!important;background:#153454!important;color:white!important;border:0!important;box-shadow:0 4px 16px rgba(21,52,84,.28)!important;padding:10px 18px!important;font-weight:600!important}
div[data-testid="stPopoverBody"]{width:360px!important;max-width:calc(100vw - 32px)!important;max-height:70vh!important;overflow-y:auto!important}
</style>
""", unsafe_allow_html=True)

# Summary snapshot from previously completed SQL analysis; not a live MySQL connection.
ratings = pd.DataFrame({
    "Category":["Books","Grocery","Ebook","Beauty","Electronics"],
    "Reviews":[100100,180018,100100,127483,153672],
    "Rated Reviews":[100084,180001,100082,127483,153672],
    "Average Rating":[4.34,4.17,4.11,3.96,3.59],
})
sentiment = pd.DataFrame({
    "Category":["Books","Grocery","Ebook","Beauty","Electronics"],
    "Positive":[83.56,77.63,76.98,71.23,60.41],
    "Neutral":[10.00,7.77,13.79,8.07,10.07],
    "Negative":[6.45,14.59,9.23,20.71,29.52],
})
negative_counts = pd.DataFrame({
    "Category":["Books","Grocery","Ebook","Beauty","Electronics"],
    "Negative Reviews":[6455,26269,9239,26397,45362],
})
issues = pd.DataFrame({
    "Category":["Beauty","Books","Ebook","Electronics"],
    "Quality Mentions":[1368,218,121,5964],
    "Product Condition Mentions":[1308,59,88,4787],
    "Authenticity Mentions":[355,42,47,543],
    "Price Issue Mentions":[1329,332,356,6339],
})
TOTAL_REVIEWS = 661373
UNIQUE_PRODUCTS = 255351
UNIQUE_CUSTOMERS = 423006

st.sidebar.markdown("## 📊 Amazon Feedback")
st.sidebar.caption("Customer Intelligence Platform")
st.sidebar.divider()
pages = [
    "Executive Overview", "Category Analysis", "Customer Feedback Analysis",
    "Product Insights", "Business Recommendations",
    "Seller / Brand / Manufacturer", "Data Coverage & Limitations"
]
page = st.sidebar.radio("DASHBOARD NAVIGATION", pages)
st.sidebar.divider()
selected = st.sidebar.multiselect("Filter categories", ratings.Category.tolist(), default=ratings.Category.tolist())
st.sidebar.caption("661,373 review records | 5 categories")
if not selected:
    st.warning("Select at least one category.")
    st.stop()

r = ratings[ratings.Category.isin(selected)].copy()
s = sentiment[sentiment.Category.isin(selected)].copy()
n = negative_counts[negative_counts.Category.isin(selected)].copy()
i = issues[issues.Category.isin(selected)].copy()
review_total = int(r.Reviews.sum())
rated_total = int(r["Rated Reviews"].sum())
avg_rating = (r["Average Rating"] * r["Rated Reviews"]).sum() / rated_total if rated_total else 0

st.markdown("""
<div class="hero">
<h1>Amazon Customer Feedback Intelligence</h1>
<p>Turn customer reviews into meaningful product and business insights.</p>
</div>
""", unsafe_allow_html=True)

# Floating chat popover is available across every dashboard page.
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

with st.popover("💬 AI Chat", help="Open the customer feedback assistant"):
    st.markdown("#### Customer Feedback Assistant")
    st.caption("Demo mode — responses use the current category summary. Gemini/API is not connected.")
    chat_area = st.container(height=260)
    with chat_area:
        for role, message in st.session_state.chat_history:
            with st.chat_message(role):
                st.markdown(message)
    with st.form("floating_chat_form", clear_on_submit=True):
        question = st.text_input("Ask about customer feedback", placeholder="e.g. Which category has the most negative feedback?")
        send = st.form_submit_button("Send", use_container_width=True)
    if send and question.strip():
        st.session_state.chat_history.append(("user", question.strip()))
        q = question.lower()
        if any(w in q for w in ["negative", "complaint", "problem"]):
            row = s.loc[s.Negative.idxmax()]
            answer = f"{row.Category} has the highest negative sentiment among the selected categories ({row.Negative:.2f}%). Inspect the original negative reviews to identify recurring causes; the summary alone cannot confirm root causes."
        elif any(w in q for w in ["rating", "satisfied", "highest"]):
            row = r.loc[r["Average Rating"].idxmax()]
            answer = f"{row.Category} has the highest average rating among the selected categories ({row['Average Rating']:.2f}/5)."
        elif any(w in q for w in ["positive", "sentiment", "compare"]):
            answer = "\n".join(f"{x.Category}: {x.Positive:.2f}% positive, {x.Negative:.2f}% negative" for x in s.itertuples())
        else:
            answer = "Prioritise recurring quality, product-condition, authenticity and pricing concerns, then validate them against individual customer reviews."
        st.session_state.chat_history.append(("assistant", answer))
        st.rerun()
    if st.session_state.chat_history and st.button("Clear chat", key="clear_floating_chat", use_container_width=True):
        st.session_state.chat_history = []
        st.rerun()

if page == "Executive Overview":
    st.subheader("Executive Overview")
    st.write("A high-level view of customer feedback, satisfaction and category performance.")
    c1,c2,c3,c4 = st.columns(4)
    c1.metric("Selected Reviews",f"{review_total:,}")
    c2.metric("Average Rating",f"{avg_rating:.2f} / 5")
    c3.metric("Unique Products",f"{UNIQUE_PRODUCTS:,}")
    c4.metric("Unique Customers",f"{UNIQUE_CUSTOMERS:,}")
    st.caption("Review count and average rating respond to the category filter. Product and customer counts are overall dataset-level figures.")
    left,right=st.columns(2)
    with left:
        st.markdown("### Average rating by category")
        fig=px.bar(r.sort_values("Average Rating"),x="Average Rating",y="Category",orientation="h",
                   text="Average Rating",color="Average Rating",color_continuous_scale=["#B9D6EA","#174A7E"],range_x=[0,5])
        fig.update_traces(texttemplate="%{text:.2f}",textposition="outside")
        fig.update_layout(coloraxis_showscale=False,xaxis_title="Rating out of 5",yaxis_title="")
        st.plotly_chart(fig,use_container_width=True)
    with right:
        st.markdown("### Review volume by category")
        fig=px.bar(r.sort_values("Reviews",ascending=False),x="Category",y="Reviews",text="Reviews",
                   color="Reviews",color_continuous_scale=["#B9D6EA","#174A7E"])
        fig.update_traces(texttemplate="%{text:,.0f}",textposition="outside")
        fig.update_layout(coloraxis_showscale=False,xaxis_title="",yaxis_title="Reviews")
        st.plotly_chart(fig,use_container_width=True)
    st.markdown("### Category performance snapshot")
    st.dataframe(r.merge(s,on="Category",how="left").round(2),hide_index=True,use_container_width=True)

elif page == "Category Analysis":
    st.subheader("Category-wise Feedback Analysis")
    st.write("Compare ratings, review volume and sentiment distribution.")
    long=s.melt(id_vars="Category",var_name="Sentiment",value_name="Percentage")
    fig=px.bar(long,x="Category",y="Percentage",color="Sentiment",barmode="stack",text="Percentage",
               color_discrete_map={"Positive":"#16856B","Neutral":"#E5A93D","Negative":"#D9534F"})
    fig.update_traces(texttemplate="%{text:.1f}%",textposition="inside")
    fig.update_layout(yaxis=dict(range=[0,100]),yaxis_title="Share of reviews (%)",xaxis_title="")
    st.plotly_chart(fig,use_container_width=True)
    st.markdown("### Category comparison")
    st.dataframe(r.merge(s,on="Category",how="left").round(2),hide_index=True,use_container_width=True)
    st.info("Grocery has 17 records with missing sentiment labels; percentages use total reviews as the denominator.")

elif page == "Customer Feedback Analysis":
    st.subheader("Customer Feedback Analysis")
    st.write("Explore positive customer experiences and negative feedback signals side by side.")

    positive_tab, negative_tab = st.tabs(["😊 Positive Feedback", "⚠️ Negative Feedback"])

    with positive_tab:
        st.markdown("### Where customers are more satisfied")
        pos = s[["Category", "Positive"]].sort_values("Positive", ascending=False)
        top_pos = pos.iloc[0]
        a, b = st.columns(2)
        a.metric("Highest positive sentiment", top_pos.Category)
        b.metric("Positive sentiment share", f"{top_pos.Positive:.2f}%")
        fig = px.bar(
            pos, x="Category", y="Positive", text="Positive", color="Positive",
            color_continuous_scale=["#B7E2D4", "#16856B"]
        )
        fig.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
        fig.update_layout(
            coloraxis_showscale=False, yaxis_title="Positive sentiment (%)",
            xaxis_title="", yaxis=dict(range=[0, 100])
        )
        st.plotly_chart(fig, use_container_width=True)
        st.markdown("**Business opportunities**")
        st.markdown(
            "- Identify categories with stronger satisfaction.\\n"
            "- Review positive comments to understand valued product attributes.\\n"
            "- Preserve strengths that consistently appear in customer feedback.\\n"
            "- Compare positive feedback with negative themes before prioritising changes."
        )
        st.warning(
            "Individual positive review text and topic extraction are not connected; "
            "this view currently shows category-level sentiment only."
        )

    with negative_tab:
        st.markdown("### Categories needing closer attention")
        top_neg = s.loc[s.Negative.idxmax()]
        a, b = st.columns(2)
        a.metric("Highest negative sentiment", top_neg.Category)
        b.metric("Negative reviews in selected categories", f"{int(n['Negative Reviews'].sum()):,}")
        left, right = st.columns(2)
        with left:
            fig = px.bar(
                s.sort_values("Negative", ascending=False), x="Category", y="Negative",
                text="Negative", color="Negative",
                color_continuous_scale=["#F3C8C5", "#B83232"]
            )
            fig.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
            fig.update_layout(
                coloraxis_showscale=False, xaxis_title="",
                yaxis_title="Negative sentiment (%)"
            )
            st.plotly_chart(fig, use_container_width=True)
        with right:
            fig = px.bar(
                n.sort_values("Negative Reviews", ascending=False),
                x="Category", y="Negative Reviews",
                color="Negative Reviews",
                color_continuous_scale=["#F3C8C5", "#B83232"]
            )
            fig.update_layout(
                coloraxis_showscale=False, xaxis_title="", yaxis_title="Negative reviews"
            )
            st.plotly_chart(fig, use_container_width=True)

        st.markdown("### Available complaint keyword indicators")
        if not i.empty:
            issue_long = i.melt(
                id_vars="Category", var_name="Issue theme", value_name="Mentions"
            )
            fig = px.bar(
                issue_long, x="Category", y="Mentions",
                color="Issue theme", barmode="group"
            )
            fig.update_layout(xaxis_title="", yaxis_title="Keyword mentions")
            st.plotly_chart(fig, use_container_width=True)
            st.dataframe(i, hide_index=True, use_container_width=True)
        st.caption(
            "Keyword totals are mentions, not unique complaints or confirmed root causes. "
            "Grocery issue counts were not available in the prior SQL results."
        )

elif page == "Product Insights":
    st.subheader("Product & Model-level Insights")
    st.write("Intended drill-down for feedback on an individual product or model.")
    st.warning("Product-level review drill-down is not connected. This app currently contains category summaries and keyword aggregates, not the complete review-level data needed to select a product and inspect its reviews.")
    a,b,c=st.columns(3)
    a.metric("Product records in product master",f"{UNIQUE_PRODUCTS:,}")
    b.metric("Product title validation","In progress")
    c.metric("Review-level drill-down","Not connected")
    st.markdown("### Planned product view")
    st.markdown("- Search by category and product ID.\n- Average rating and review volume.\n- Positive and negative sentiment split.\n- Common strengths and complaints.\n- Representative customer review excerpts.\n- Suggested areas for product improvement.")
    st.info("Product titles were inconsistent in some categories during SQL validation. Show product names only after their mapping is verified.")

elif page == "Business Recommendations":
    st.subheader("Business Insights & Recommendations")
    best=r.loc[r["Average Rating"].idxmax()]
    lowest=r.loc[r["Average Rating"].idxmin()]
    most_neg=s.loc[s.Negative.idxmax()]
    a,b,c=st.columns(3)
    a.metric("Highest-rated category",best.Category,f"{best['Average Rating']:.2f} / 5")
    b.metric("Lowest-rated category",lowest.Category,f"{lowest['Average Rating']:.2f} / 5")
    c.metric("Highest negative sentiment",most_neg.Category,f"{most_neg.Negative:.2f}%")
    st.markdown("### Key findings")
    st.markdown(f"**Strongest-rated:** {best.Category} has the highest average rating ({best['Average Rating']:.2f}/5) among selected categories.\n\n"
                f"**Needs attention:** {lowest.Category} has the lowest average rating ({lowest['Average Rating']:.2f}/5). Review-level investigation is needed to identify causes.\n\n"
                f"**Negative sentiment priority:** {most_neg.Category} has the highest negative sentiment ({most_neg.Negative:.2f}%).")
    st.markdown("### Recommended business actions")
    st.markdown("- **Product quality:** Investigate repeated quality-related feedback.\n"
                "- **Product condition:** Review reports of damaged, defective or poorly packaged products.\n"
                "- **Authenticity:** Validate authenticity-related concerns before drawing conclusions.\n"
                "- **Customer experience:** Prioritise negative reviews marked helpful by other customers.\n"
                "- **Continuous monitoring:** Track ratings and sentiment as new feedback becomes available.")
    st.caption("Recommendations are category-level guidance, not confirmed product root causes.")

elif page == "Seller / Brand / Manufacturer":
    st.subheader("Seller, Brand & Manufacturer Intelligence")
    st.write(
        "Explore how customer feedback can be translated into business-level monitoring "
        "for sellers, brands and manufacturers."
    )
    st.warning(
        "Illustrative demo only: every entity name, relationship, rating, review count, "
        "sentiment value and recommendation below is fictional. These are not actual "
        "Amazon seller, brand or manufacturer records and must not be presented as verified findings."
    )

    demo_entities = pd.DataFrame([
        {
            "Seller": "Northstar Retail (Demo)",
            "Brand": "BrightNest (Demo)",
            "Manufacturer": "Orion Consumer Works (Demo)",
            "Category": "Electronics",
            "Demo Reviews": 1250,
            "Average Rating": 3.8,
            "Positive (%)": 68,
            "Negative (%)": 24,
            "Main Feedback Theme": "Packaging and product condition"
        },
        {
            "Seller": "UrbanCart Online (Demo)",
            "Brand": "PureGlow (Demo)",
            "Manufacturer": "Aster Personal Care Labs (Demo)",
            "Category": "Beauty",
            "Demo Reviews": 980,
            "Average Rating": 4.1,
            "Positive (%)": 76,
            "Negative (%)": 16,
            "Main Feedback Theme": "Product performance"
        },
        {
            "Seller": "PageTurn Marketplace (Demo)",
            "Brand": "LearnLeaf (Demo)",
            "Manufacturer": "Evergreen Media House (Demo)",
            "Category": "Books",
            "Demo Reviews": 760,
            "Average Rating": 4.4,
            "Positive (%)": 85,
            "Negative (%)": 7,
            "Main Feedback Theme": "Content quality and edition accuracy"
        },
    ])
    st.markdown("### Example business-entity feedback overview")
    st.dataframe(demo_entities, hide_index=True, use_container_width=True)

    st.markdown("### Compare business entities")
    entity_level = st.selectbox(
        "Choose analysis level",
        ["Seller", "Brand", "Manufacturer"],
        key="demo_entity_level"
    )
    entity_col = entity_level
    grouped = demo_entities.groupby(entity_col, as_index=False).agg(
        {"Demo Reviews": "sum", "Average Rating": "mean",
         "Positive (%)": "mean", "Negative (%)": "mean"}
    )
    left, right = st.columns(2)
    with left:
        fig = px.bar(
            grouped, x=entity_col, y="Average Rating", text="Average Rating",
            color="Average Rating", color_continuous_scale=["#B9D6EA", "#174A7E"],
            range_y=[0, 5], title=f"Demo average rating by {entity_level.lower()}"
        )
        fig.update_traces(texttemplate="%{text:.1f}", textposition="outside")
        fig.update_layout(coloraxis_showscale=False, xaxis_title="", yaxis_title="Rating / 5")
        st.plotly_chart(fig, use_container_width=True)
    with right:
        sentiment_demo = grouped.melt(
            id_vars=entity_col, value_vars=["Positive (%)", "Negative (%)"],
            var_name="Feedback type", value_name="Share"
        )
        fig = px.bar(
            sentiment_demo, x=entity_col, y="Share", color="Feedback type",
            barmode="group", title=f"Demo sentiment by {entity_level.lower()}",
            color_discrete_map={"Positive (%)": "#16856B", "Negative (%)": "#D9534F"}
        )
        fig.update_layout(xaxis_title="", yaxis_title="Illustrative share (%)")
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("### How feedback can guide business action")
    st.markdown(
        "- **Seller:** Repeated delivery, packaging or fulfilment complaints can trigger "
        "a seller operations review.\\n"
        "- **Brand:** Repeated product-experience feedback can help a brand prioritise "
        "product positioning, instructions or customer support.\\n"
        "- **Manufacturer:** Verified defect or durability patterns can inform quality "
        "control and manufacturing checks.\\n"
        "- **Shared accountability:** A product issue may involve more than one party; "
        "validate the supply-chain relationship and review evidence before assigning responsibility."
    )
    st.info(
        "In the actual project dataset, verified seller, brand and manufacturer mappings "
        "are not populated. Replace this demo table only after obtaining and validating "
        "reliable entity-to-product relationships."
    )

elif page == "Data Coverage & Limitations":
    st.subheader("Data Coverage & Project Readiness")
    readiness=pd.DataFrame({
        "Analysis area":["Category-level review volume","Category-level average rating","Category-level sentiment",
                        "Keyword issue indicators","Individual product review drill-down","Verified brand mapping",
                        "Verified manufacturer mapping","Verified seller mapping","Floating chat assistant","Live MySQL connection"],
        "Current status":["Available in summary snapshot","Available in summary snapshot","Available in summary snapshot",
                          "Partially available","Not connected","Not populated","Not populated","Not populated",
                          "Demo pop-up chat only — no generative AI/API","Not connected — static summary data"],
    })
    st.dataframe(readiness,hide_index=True,use_container_width=True)
    st.markdown("### Important data notes")
    st.markdown("- Dashboard values are a summary snapshot from previous SQL analysis; they do not refresh from MySQL.\n"
                "- Keyword counts are mentions, not unique reviews or confirmed root causes.\n"
                "- Grocery keyword issue counts were not available in the earlier result.\n"
                "- Product-title mappings need validation before product-level conclusions.\n"
                "- Seller, brand and manufacturer records must be sourced and verified before comparisons.")
    st.success("The prototype demonstrates how review volume, ratings, sentiment and complaint indicators can help businesses identify categories for closer investigation.")

st.divider()
st.caption("AI-Powered Customer Feedback Intelligence & Insight Generation System | Dashboard prototype | Amazon review dataset | Summary data from SQL analysis")
