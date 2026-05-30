
import streamlit as st
import plotly.express as px

def show_insights(df):

    st.title("📊 Performance Insights")

    st.markdown("""
    Distribusi EV digunakan untuk melihat
    persebaran kualitas kandidat.
    """)

    fig = px.histogram(
        df,
        x="EV",
        nbins=20
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.dataframe(
        df["EV"].describe()
    )
