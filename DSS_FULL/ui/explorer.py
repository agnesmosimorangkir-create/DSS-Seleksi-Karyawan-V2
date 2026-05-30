
import streamlit as st

def show_explorer(df):

    st.title("👥 Candidate Explorer")

    kandidat = st.selectbox(
        "Pilih Kandidat",
        df["Nama"]
    )

    data = df[
        df["Nama"] == kandidat
    ]

    st.dataframe(
        data,
        use_container_width=True
    )
