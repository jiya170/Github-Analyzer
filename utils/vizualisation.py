import plotly.express as px
import pandas as pd


#  Language chart
def plot_languages(lang_data):
    df = pd.DataFrame({
        "Language": lang_data.index,
        "Count": lang_data.values
    })

    fig = px.pie(df, names="Language", values="Count", title="Most Used Languages")
    return fig


#  Top repos chart
def plot_top_repos(df):
    fig = px.bar(
        df,
        x="name",
        y="stars",
        title="Top Repositories by Stars"
    )
    return fig


#  Forks vs Stars (optional extra)
def plot_stars_forks(df):
    fig = px.scatter(
        df,
        x="stars",
        y="forks",
        size="stars",
        hover_name="name",
        title="Stars vs Forks"
    )
    return fig