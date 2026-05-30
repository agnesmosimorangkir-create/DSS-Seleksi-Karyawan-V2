
import streamlit as st

def show_decision_strategies(df):

    st.title("🔍 Decision Strategies")

    st.markdown("""
    Perbandingan beberapa pendekatan
    pengambilan keputusan pada kondisi
    ketidakpastian.
    """)

    col1,col2 = st.columns(2)

    with col1:

        st.subheader("Maximax")

        st.dataframe(
            df[
                [
                    "Nama",
                    "Maximax"
                ]
            ]
            .sort_values(
                by="Maximax",
                ascending=False
            )
            .head(10)
        )

    with col2:

        st.subheader("Maximin")

        st.dataframe(
            df[
                [
                    "Nama",
                    "Maximin"
                ]
            ]
            .sort_values(
                by="Maximin",
                ascending=False
            )
            .head(10)
        )

    st.subheader("Hurwicz")

    st.dataframe(
        df[
            [
                "Nama",
                "Hurwicz"
            ]
        ]
        .sort_values(
            by="Hurwicz",
            ascending=False
        )
        .head(10)
    )
