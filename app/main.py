import streamlit as st
import pandas as pd
import plotly.express as px
from wordcloud import WordCloud
import matplotlib.pyplot as plt

# --- 1. SETTINGS & PROFESSIONAL STYLING ---
st.set_page_config(page_title="Poll Results Visualizer", layout="wide")

st.markdown("""
    <style>
    html, body, [class*="css"] { font-family: 'Segoe UI', sans-serif; }
    .stButton>button { width: 100%; border-radius: 5px; height: 3em; background-color: #1a5276; color: white; font-weight: bold; }
    .stMetric { background-color: #fcfcfc; padding: 15px; border-radius: 10px; border: 1px solid #eeeeee; }
    </style>
    """, unsafe_allow_html=True)

st.title("📊 Poll Results Visualizer")
st.markdown("#### *Simplifying Complex Survey Data into Clear Insights*")
# --- 2. DATA MANAGEMENT [cite: 263, 266] ---
st.sidebar.header("📂 Data Management")
uploaded_file = st.sidebar.file_uploader("Upload Poll Data (CSV)", type="csv")

if 'cleaned_df' not in st.session_state: st.session_state.cleaned_df = None
if 'raw_df' not in st.session_state: st.session_state.raw_df = None
if 'file_name' not in st.session_state: st.session_state.file_name = "Survey Data"

if uploaded_file is not None:
    # Capture dataset name for chart titles
    st.session_state.file_name = uploaded_file.name.replace(".csv", "").title()
    
    if st.session_state.raw_df is None:
        st.session_state.raw_df = pd.read_csv(uploaded_file)
    
    if st.sidebar.button("🧹 Clean & Process Data"):
        # Data Cleaning Steps [cite: 281, 282]
        processed = st.session_state.raw_df.copy()
        processed = processed.drop_duplicates()
        processed.columns = [c.strip().replace("_", " ").title() for c in processed.columns]
        st.session_state.cleaned_df = processed
        st.sidebar.success(f"'{st.session_state.file_name}' Cleaned!")

    is_cleaned = st.session_state.cleaned_df is not None
    working_df = st.session_state.cleaned_df if is_cleaned else st.session_state.raw_df
    
    # --- 3. DATA AUDIT SUMMARY [cite: 312, 320] ---
    st.subheader(f"📋 Data Audit: {st.session_state.file_name}")
    col_x, col_y, col_z = st.columns(3)
    col_x.metric("Total Responses", len(st.session_state.raw_df))
    removed = len(st.session_state.raw_df) - len(working_df) if is_cleaned else 0
    col_y.metric("Rows Cleaned", removed)
    col_z.metric("Analysis Mode", "Cleaned" if is_cleaned else "Raw")

    st.divider()

    # --- 4. DATA-DRIVEN VISUALIZATIONS [cite: 284, 290] ---
    st.header(f"📈 {st.session_state.file_name} Insights")
    selected_col = st.selectbox("Select a question to visualize:", working_df.columns, key="v_choice")

    plot_df = working_df.copy()

    # Smart Sorting & Time Formatting Logic
    if pd.api.types.is_numeric_dtype(plot_df[selected_col]):
        plot_df[selected_col] = plot_df[selected_col].fillna(0).astype(int)
        
        counts_df = plot_df[selected_col].value_counts().reset_index()
        counts_df.columns = [selected_col, 'Number of People']
        counts_df = counts_df.sort_values(by=selected_col) # Sort by number order

        def format_time_label(hr):
            if hr == 0 or hr == 24: return "12:00 AM"
            elif hr == 12: return "12:00 PM"
            elif hr < 12: return f"{hr}:00 AM"
            else: return f"{hr-12}:00 PM"

        if any(word in selected_col.lower() for word in ["time", "hour", "at"]):
            counts_df[selected_col] = counts_df[selected_col].apply(format_time_label)
            x_label = "Time Segment"
        else:
            unit = "Years" if "Age" in selected_col else "Units"
            counts_df[selected_col] = counts_df[selected_col].astype(str) + f" {unit}"
            x_label = selected_col
    else:
        counts_df = plot_df[selected_col].value_counts().reset_index()
        counts_df.columns = [selected_col, 'Number of People']
        x_label = "Response Category"

    v1, v2 = st.columns(2)
    with v1:
        # Monochromatic Bar Chart with Dataset Name in Title
        fig_bar = px.bar(counts_df, x=selected_col, y='Number of People',
                         template="plotly_white", color_discrete_sequence=['#2E86C1'],
                         title=f"{st.session_state.file_name}: {selected_col} Distribution")
        fig_bar.update_layout(xaxis_title=x_label, yaxis_title="Number of People", margin=dict(b=100))
        fig_bar.update_xaxes(tickangle=45) # Keep labels visible
        fig_bar.update_yaxes(tickformat="d") # Whole numbers only
        st.plotly_chart(fig_bar, use_container_width=True)

    with v2:
        # Donut Chart for Percentage Share
        fig_pie = px.pie(counts_df, names=selected_col, values='Number of People',
                         hole=0.5, template="plotly_white",
                         color_discrete_sequence=px.colors.sequential.Blues_r,
                         title=f"{st.session_state.file_name}: Percentage Split")
        st.plotly_chart(fig_pie, use_container_width=True)

    # --- 5. FEEDBACK ANALYSIS [cite: 298] ---
    st.divider()
    st.header(f"💬 Feedback Summary for {st.session_state.file_name}")
    text_cols = working_df.select_dtypes(include=['object']).columns
    if len(text_cols) > 0:
        word_col = st.selectbox("Select comment column:", text_cols, key="w_choice")
        if st.button("Generate Summary"):
            text_data = " ".join(working_df[word_col].dropna().astype(str))
            if len(text_data) > 5:
                fl, fr = st.columns([2, 1])
                with fl:
                    wc = WordCloud(background_color="white", width=1200, height=600, colormap='Blues').generate(text_data)
                    fig_wc, ax = plt.subplots()
                    ax.imshow(wc, interpolation='bilinear'); ax.axis("off")
                    st.pyplot(fig_wc)
                with fr:
                    st.write("### 🔝 Common Keywords")
                    words = [w.lower() for w in text_data.split() if len(w) > 3]
                    st.table(pd.Series(words).value_counts().head(8).reset_index().rename(columns={'index':'Word', 0:'Count'}))
else:
    st.info("👋 Start by uploading your poll dataset (.csv) in the sidebar.")