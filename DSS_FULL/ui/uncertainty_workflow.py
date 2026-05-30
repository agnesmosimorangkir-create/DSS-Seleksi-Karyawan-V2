
import streamlit as st

from modules.uncertainty import calculate_uncertainty

def show_uncertainty():

    st.title("📈 Uncertainty Analysis")

    if "ev_eol" not in st.session_state:

        st.warning(
            "Hitung EV & EOL terlebih dahulu."
        )

        return

    df = st.session_state["ev_eol"]

    if st.button("Analisis Uncertainty"):

        hasil = calculate_uncertainty(df)

        st.session_state["uncertainty"] = hasil

        st.success(
            "Analisis uncertainty berhasil"
        )

        st.dataframe(
            hasil[
                [
                    "Nama",
                    "Maximax",
                    "Maximin",
                    "Laplace",
                    "Hurwicz"
                ]
            ]
            .sort_values(
                by="Hurwicz",
                ascending=False
            ),
            width="stretch"
        )
