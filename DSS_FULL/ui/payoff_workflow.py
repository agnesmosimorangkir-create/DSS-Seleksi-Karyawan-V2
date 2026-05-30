
import streamlit as st

from modules.payoff import calculate_payoff

def show_payoff_workflow():

    st.title("⚙️ Generate Payoff Matrix")

    if "preprocessed" not in st.session_state:

        st.warning(
            "Lakukan preprocessing terlebih dahulu."
        )

        return

    df = st.session_state["preprocessed"]

    if st.button("Generate Payoff Matrix"):

        df_payoff = calculate_payoff(df)

        st.session_state["payoff"] = df_payoff

        st.success(
            "Payoff Matrix berhasil dibuat"
        )

        st.dataframe(
            df_payoff[
                [
                    "ID_Kandidat",
                    "Nama",
                    "Payoff_S1",
                    "Payoff_S2",
                    "Payoff_S3"
                ]
            ],
            width="stretch"
        )
