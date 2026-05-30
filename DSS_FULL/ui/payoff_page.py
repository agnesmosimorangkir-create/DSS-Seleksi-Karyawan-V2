
import streamlit as st

def show_payoff(df):

    st.title("🧮 Payoff Engine")

    st.markdown("""
    Payoff menunjukkan tingkat kesesuaian kandidat
    pada masing-masing kondisi bisnis.
    """)

    payoff = df[
        [
            "ID_Kandidat",
            "Nama",
            "Payoff_S1",
            "Payoff_S2",
            "Payoff_S3"
        ]
    ]

    st.dataframe(
        payoff,
        use_container_width=True
    )
