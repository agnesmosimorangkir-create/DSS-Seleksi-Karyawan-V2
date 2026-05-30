
import streamlit as st
import plotly.express as px

def show_montecarlo(mc_result):

    st.title("🎲 Monte Carlo Lab")

    st.markdown("""
    Simulasi Monte Carlo digunakan untuk menguji
    kestabilan keputusan ketika probabilitas state
    berubah secara acak.
    """)

    st.dataframe(
        mc_result,
        use_container_width=True
    )

    fig = px.bar(
        mc_result.head(10),
        x="ID_Kandidat",
        y="Persentase",
        title="Top Kandidat Berdasarkan Win Rate"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )
