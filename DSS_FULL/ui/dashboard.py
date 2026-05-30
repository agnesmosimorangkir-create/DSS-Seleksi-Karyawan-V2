
import streamlit as st

def show_dashboard(df):

    st.title("🚀 Executive Overview")

    st.markdown("""
    Sistem Pendukung Keputusan (DSS) ini digunakan untuk membantu perusahaan
    memilih kandidat terbaik berdasarkan berbagai kriteria dengan
    mempertimbangkan ketidakpastian kondisi bisnis di masa depan.
    """)

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Jumlah Kandidat",
        len(df)
    )

    col2.metric(
        "Jumlah State",
        3
    )

    col3.metric(
        "Monte Carlo",
        "1000 Simulasi"
    )

    st.divider()

    st.subheader("🏆 Top 10 Kandidat Berdasarkan EV")

    top10 = (
        df[
            [
                "ID_Kandidat",
                "Nama",
                "EV"
            ]
        ]
        .sort_values(
            by="EV",
            ascending=False
        )
        .head(10)
    )

    st.dataframe(
        top10,
        use_container_width=True
    )
