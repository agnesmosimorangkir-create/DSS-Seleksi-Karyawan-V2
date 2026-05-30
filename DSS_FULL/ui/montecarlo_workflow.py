
import streamlit as st

from modules.montecarlo import run_monte_carlo

def show_montecarlo_workflow():

    st.title("🎲 Monte Carlo Simulation")

    if "utility" not in st.session_state:

        st.warning(
            "Hitung utility terlebih dahulu."
        )

        return

    df = st.session_state["utility"]

    n_sim = st.selectbox(
        "Jumlah Simulasi",
        [100,500,1000,5000]
    )

    if st.button("Run Monte Carlo"):

        hasil = run_monte_carlo(
            df,
            n_simulation=n_sim
        )

        st.session_state["mc_result"] = hasil

        st.success(
            "Monte Carlo selesai"
        )

        st.dataframe(
            hasil,
            width="stretch"
        )
