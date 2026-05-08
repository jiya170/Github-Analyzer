import pandas as pd

#  Convert repos into DataFrame(rows and column)
def create_df(repos):
    data = []

    for repo in repos:
        data.append({
            "name": repo["name"],
            "language": repo["language"],
            "stars": repo["stargazers_count"],
            "forks": repo["forks_count"]
        })

    df = pd.DataFrame(data)
    return df


#  Language analysis(how much time a language is use)
def language_analysis(df):
    lang_count = df["language"].value_counts()
    return lang_count


#  Top repositories(top 5 repo)
def top_repos(df, n=5):
    top = df.sort_values(by="stars", ascending=False).head(n)
    return top


#  Basic stats(overall summary)
def get_stats(df):
    stats = {
        "total_repos": len(df),
        "total_stars": df["stars"].sum(),
        "avg_stars": df["stars"].mean()
    }
    return stats