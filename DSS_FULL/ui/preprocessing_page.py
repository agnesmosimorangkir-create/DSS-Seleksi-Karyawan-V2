
import streamlit as st

from modules.preprocessing import load_and_prepare_data

def show_preprocessing():

    st.title("🔧 Preprocessing Data")

    if "data" not in st.session_state:

        st.warning(
            "Silakan upload dataset terlebih dahulu."
        )

        return

    df = st.session_state["data"]

    st.subheader("Data Awal")

    st.dataframe(
        df.head(),
        width="stretch"
    )

    if st.button("Generate Normalisasi"):

        df_norm = load_and_prepare_data(df)

        st.session_state["preprocessed"] = df_norm

        st.success(
            "Normalisasi berhasil dilakukan"
        )

        st.subheader(
            "Data Setelah Normalisasi"
        )

        st.dataframe(
            df_norm.head(),
            width="stretch"
        )
