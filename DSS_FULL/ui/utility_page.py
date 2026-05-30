
import streamlit as st

def show_utility(df):

    st.title("⚖️ Utility Assessment")

    st.markdown("""
    Utility digunakan untuk menggambarkan
    preferensi terhadap risiko dalam proses
    pengambilan keputusan.
    """)

    hasil = (
        df[
            [
                "ID_Kandidat",
                "Nama",
                "Expected_Utility"
            ]
        ]
        .sort_values(
            by="Expected_Utility",
            ascending=False
        )
    )

    st.dataframe(
        hasil,
        use_container_width=True
    )
