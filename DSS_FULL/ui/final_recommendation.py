
import streamlit as st

def show_final_recommendation():

    st.title("🏆 Final Recommendation")

    if "utility" not in st.session_state:

        st.warning(
            "Selesaikan seluruh proses DSS terlebih dahulu."
        )

        return

    df = st.session_state["utility"]

    terbaik = (
        df
        .sort_values(
            by="EV",
            ascending=False
        )
        .iloc[0]
    )

    st.success(
        f"🥇 Kandidat Terbaik: {terbaik['Nama']}"
    )

    col1,col2,col3 = st.columns(3)

    col1.metric(
        "EV",
        round(
            terbaik["EV"],
            4
        )
    )

    col2.metric(
        "EOL",
        round(
            terbaik["EOL"],
            4
        )
    )

    col3.metric(
        "Utility",
        round(
            terbaik["Expected_Utility"],
            4
        )
    )

    if "mc_result" in st.session_state:

        st.subheader(
            "Monte Carlo Result"
        )

        st.dataframe(
            st.session_state["mc_result"].head(),
            width="stretch"
        )
