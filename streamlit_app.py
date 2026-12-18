#Wardrobo - Streamlit Web App
#Web front end for Wardrobo. All wardrobe logic in wardrobo_logic.py


#IMPORTS
import streamlit as st

from wardrobo_logic import CAPSULES, available_capsules, coming_soon_capsules, load_csv


#PAGE SETUP
st.set_page_config(page_title="Wardrobo", page_icon="👔")

st.title("Wardrobo")
st.write("Your personal Wardrobe Robot: catalog, analyze, and optimize your wardrobe.")

builder_tab, analyst_tab, stylist_tab = st.tabs(["Builder", "Analyst", "Stylist"])


#BUILDER TAB
with builder_tab:
    st.header("Wardrobe Builder")
    st.write("In fashion, a capsule is a collection of versatile clothing items "
             "that can be easily mixed and matched to create a variety of outfits.")

    capsule_name = st.selectbox("Choose a capsule", available_capsules())
    base = CAPSULES[capsule_name]
    capsule = load_csv(base + "_capsule.csv")
    catalog_key = base + "_catalog"
    catalog_file = "sample_data/" + catalog_key + ".csv"

    if catalog_key not in st.session_state:
        st.session_state[catalog_key] = load_csv(catalog_file)

    st.subheader("Your catalog")
    st.dataframe(st.session_state[catalog_key], hide_index=True)

    if capsule:
        st.dataframe(capsule, hide_index=True)
    else:
        st.error("Could not find " + base + "_capsule.csv in the app folder.")

    st.caption("Coming soon: " + ", ".join(coming_soon_capsules()))


#ANALYST TAB
with analyst_tab:
    st.header("Wardrobe Analyst")
    st.info("Coming soon")


#STYLIST TAB
with stylist_tab:
    st.header("Wardrobe Stylist")
    st.info("Coming soon")
