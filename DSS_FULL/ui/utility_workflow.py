
import streamlit as st

from modules.utility import calculate_utility

def show_utility_workflow():

    st.title("⚖️ Utility Analysis")

    if "uncertainty" not in st.session_state:

        st.warning(
            "Lakukan uncertainty analysis terlebih dahulu."
        )

        return

    df = st.session_state["uncertainty"]

    if st.button("Hitung Utility"):

        hasil = calculate_utility(df)

        st.session_state["utility"] = hasil

        st.success(
            "Expected Utility berhasil dihitung"
        )

        st.dataframe(
            hasil[
                [
                    "Nama",
                    "Expected_Utility"
                ]
            ]
            .sort_values(
                by="Expected_Utility",
                ascending=False
            ),
            width="stretch"
        )
