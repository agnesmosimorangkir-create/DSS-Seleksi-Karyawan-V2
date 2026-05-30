
import streamlit as st

from modules.ev_eol import calculate_ev_eol

def show_ev_eol():

    st.title("💎 EV & EOL Analysis")

    if "payoff" not in st.session_state:

        st.warning(
            "Generate payoff matrix terlebih dahulu."
        )

        return

    df = st.session_state["payoff"]

    if st.button("Hitung EV dan EOL"):

        hasil = calculate_ev_eol(df)

        st.session_state["ev_eol"] = hasil

        st.success(
            "EV dan EOL berhasil dihitung"
        )

        st.dataframe(
            hasil[
                [
                    "ID_Kandidat",
                    "Nama",
                    "EV",
                    "EOL",
                    "Rank_EV"
                ]
            ]
            .sort_values(
                by="EV",
                ascending=False
            ),
            width="stretch"
        )
