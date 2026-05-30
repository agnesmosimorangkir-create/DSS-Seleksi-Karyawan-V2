
import streamlit as st

from ui.upload_page import show_upload
from ui.preprocessing_page import show_preprocessing
from ui.payoff_workflow import show_payoff_workflow
from ui.ev_eol_workflow import show_ev_eol
from ui.uncertainty_workflow import show_uncertainty
from ui.utility_workflow import show_utility_workflow
from ui.montecarlo_workflow import show_montecarlo_workflow
from ui.final_recommendation import show_final_recommendation

st.set_page_config(
    page_title="DSS Seleksi Karyawan",
    page_icon="🏆",
    layout="wide"
)

st.sidebar.title("🏆 DSS Talent Selection")

menu = st.sidebar.radio(
    "Menu",
    [
        "🏠 Beranda",
        "📂 Upload Dataset",
        "🔧 Preprocessing",
        "⚙️ Payoff Matrix",
        "💎 EV & EOL",
        "📈 Uncertainty Analysis",
        "⚖️ Utility Analysis",
        "🎲 Monte Carlo Simulation",
        "🏆 Final Recommendation"
    ]
)

if menu == "🏠 Beranda":

    st.title("🏆 Sistem Pendukung Keputusan Seleksi Karyawan")

    st.markdown("""
    Sistem ini membantu perusahaan memilih kandidat terbaik
    menggunakan pendekatan Decision Support System (DSS).

    Metode yang digunakan:

    - Payoff Matrix
    - Expected Value (EV)
    - Expected Opportunity Loss (EOL)
    - Maximax
    - Maximin
    - Laplace
    - Hurwicz
    - Expected Utility
    - Monte Carlo Simulation
    """)

elif menu == "📂 Upload Dataset":
    show_upload()

elif menu == "🔧 Preprocessing":
    show_preprocessing()

elif menu == "⚙️ Payoff Matrix":
    show_payoff_workflow()

elif menu == "💎 EV & EOL":
    show_ev_eol()

elif menu == "📈 Uncertainty Analysis":
    show_uncertainty()

elif menu == "⚖️ Utility Analysis":
    show_utility_workflow()

elif menu == "🎲 Monte Carlo Simulation":
    show_montecarlo_workflow()

elif menu == "🏆 Final Recommendation":
    show_final_recommendation()
