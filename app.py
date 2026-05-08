import streamlit as st

from services.github_api import get_user_info, get_repos, get_languages
from utils.data_preprocessing import create_df, language_analysis, top_repos, get_stats
from utils.vizualisation import plot_languages, plot_top_repos
from services.ai_analyzer import analyze_profile

st.set_page_config(page_title="GitHub AI Analyzer", layout="wide")
st.markdown("""
<style>

/* 🌑 Background */
.stApp {
    background-color: #0b0f19;
    color: #ffffff;
}

/* 📦 Main container */
.block-container {
    padding-top: 2rem;
    padding-left: 3rem;
    padding-right: 3rem;
}

/* 🔵 Headings */
h1, h2, h3 {
    color: #7dd3fc !important;
}

/* 📊 Metrics cards */
[data-testid="metric-container"] {
    background-color: #111827;
    border: 1px solid #1f2937;
    padding: 15px;
    border-radius: 12px;
    box-shadow: 0px 0px 10px rgba(0, 150, 255, 0.1);
}

/* 📁 Dataframe styling */
.stDataFrame {
    background-color: #111827;
}

/* 🔘 Input box */
input {
    background-color: #111827 !important;
    color: white !important;
    border: 1px solid #374151 !important;
}


/* 📊 Buttons */
.stButton button {
    background-color: #2563eb;
    color: white;
    border-radius: 8px;
    padding: 8px 16px;
    border: none;
}

.stButton button:hover {
    background-color: #1d4ed8;
}

/* 🤖 AI box */
.ai-box {
    background-color: #0f172a;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #1e3a8a;
    color: #e5e7eb;
    box-shadow: 0px 0px 15px rgba(59,130,246,0.2);
}

</style>
""", unsafe_allow_html=True)

st.title(" GitHub Repo Analyzer + AI Insights")

# Input
username = st.text_input("Enter GitHub Username")

if username:

    # Fetch data
    user = get_user_info(username)
    repos = get_repos(username)

    if not repos:
        st.error("User not found or no repos available")
    else:

        #  Processing
        df = create_df(repos)
        lang_data = language_analysis(df)
        stats = get_stats(df)

        #  Profile Section
        st.subheader(" Profile Info")
        st.write(f"Name: {user.get('name')}")
        st.write(f"Bio: {user.get('bio')}")
        st.write(f"Followers: {user.get('followers')}")
        st.write(f"Public Repos: {user.get('public_repos')}")

        # Stats
        st.subheader("Stats")
        st.write(stats)

        # Charts
        st.subheader(" Language Distribution")
        st.plotly_chart(plot_languages(lang_data))

        st.subheader(" Top Repositories")
        st.plotly_chart(plot_top_repos(top_repos(df)))

        #  AI Section
        st.subheader(" AI Analysis")

        with st.spinner("AI is analyzing profile..."):
            ai_result = analyze_profile(df, lang_data, stats)
            st.write(ai_result)