
import streamlit as st

def show_recommendation(df, mc_result):

    st.title("🏆 Hiring Recommendation")

    kandidat = (
        df
        .sort_values(
            by="EV",
            ascending=False
        )
        .iloc[0]
    )

    st.success(
        f"🥇 Kandidat Terbaik: {kandidat['Nama']}"
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "EV",
        round(kandidat["EV"], 4)
    )

    col2.metric(
        "EOL",
        round(kandidat["EOL"], 4)
    )

    col3.metric(
        "Expected Utility",
        round(
            kandidat["Expected_Utility"],
            4
        )
    )

    st.divider()

    st.subheader("🎲 Hasil Monte Carlo")

    st.dataframe(
        mc_result.head(5),
        use_container_width=True
    )

    st.info("""
    Berdasarkan EV, EOL, Expected Utility,
    dan hasil Monte Carlo Simulation,
    kandidat ini direkomendasikan sebagai
    pilihan utama perusahaan.
    """)
