
import streamlit as st
import plotly.express as px

def show_value_assessment(df):

    st.title("💎 Value Assessment")

    st.markdown("""
    EV menunjukkan nilai harapan kandidat.

    EOL menunjukkan kerugian kesempatan
    jika kandidat terbaik tidak dipilih.
    """)

    hasil = (
        df[
            [
                "ID_Kandidat",
                "Nama",
                "EV",
                "EOL"
            ]
        ]
        .sort_values(
            by="EV",
            ascending=False
        )
    )

    st.dataframe(
        hasil,
        use_container_width=True
    )

    st.subheader("Top 10 EV")

    fig = px.bar(
        hasil.head(10),
        x="Nama",
        y="EV"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )
