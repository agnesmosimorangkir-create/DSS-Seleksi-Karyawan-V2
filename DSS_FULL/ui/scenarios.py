
import streamlit as st
import pandas as pd

def show_scenarios():

    st.title("🎯 Business Scenarios")

    st.markdown("""
    DSS menggunakan tiga kondisi bisnis
    yang mungkin terjadi di masa depan.
    """)

    st.subheader("S1 - Growth Mode")

    st.info("""
    Perusahaan sedang berkembang dan lebih
    membutuhkan pengalaman serta kemampuan teknis.
    """)

    st.subheader("S2 - Balanced Mode")

    st.info("""
    Kondisi perusahaan stabil sehingga seluruh
    kriteria dianggap relatif seimbang.
    """)

    st.subheader("S3 - Efficiency Mode")

    st.info("""
    Perusahaan fokus pada efisiensi sehingga
    soft skills dan kedisiplinan menjadi prioritas.
    """)
