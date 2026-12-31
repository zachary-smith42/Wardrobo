#Wardrobo - Streamlit Web App
#Web front end for Wardrobo. All wardrobe logic in wardrobo_logic.py


#IMPORTS
import streamlit as st
import pandas as pd

from wardrobo_logic import BASICS, CAPSULES, COLUMNS, ITEM_ATTIRES, ITEM_CATEGORIES, ITEM_COLORS, ITEM_PATTERNS, ITEM_TYPES, available_capsules, coming_soon_capsules, load_csv, next_item_id, missing_basics 


#PAGE SETUP
st.set_page_config(page_title="Wardrobo", page_icon="👔", layout="wide")

st.markdown("""
<style>
h1, h2, h3 { text-align: center; }
[data-testid="stMarkdown"] p { text-align: center; }
.stTabs [role="tablist"] { justify-content: center; }
</style>
""", unsafe_allow_html=True)

#FUNCTION - SAVE CATALOG EDITS
def save_edits(catalog_key, editor_key):
    """Apply table edits to the saved catalog and fill in new Item_IDs."""
    changes = st.session_state[editor_key]
    catalog = st.session_state[catalog_key].copy().astype("object")

    for row_number, new_values in changes["edited_rows"].items():
        for column, value in new_values.items():
            catalog.at[catalog.index[row_number], column] = value

    catalog = catalog.drop(catalog.index[changes["deleted_rows"]])

    for new_row in changes["added_rows"]:
        catalog = pd.concat([catalog, pd.DataFrame([new_row])], ignore_index=True)
    catalog = catalog.reset_index(drop=True)

    for i in catalog.index:
        category = catalog.at[i, "Item_Category"]
        item_id = catalog.at[i, "Item_ID"]
        if pd.notna(category) and category != "" and (pd.isna(item_id) or item_id == ""):
            catalog.at[i, "Item_ID"] = next_item_id(catalog.fillna("").to_dict("records"), category)

    st.session_state[catalog_key] = catalog
    st.session_state[catalog_key + "_version"] += 1


st.title("Wardrobo")
st.markdown("Your personal Wardrobe Robot,\n\ndesigned to help you to catalog, analyze, curate, and optimize your wardrobe.")

builder_tab, analyst_tab, stylist_tab, tailor_tab = st.tabs(["Builder", "Analyst", "Stylist", "Tailor"])

#BUILDER TAB

#ADD BRAND AUTO-FILL HERE                    HERE                          HERE                           HERE                        HERE

with builder_tab:
    st.header("Wardrobe Builder")
    st.markdown("A capsule is a collection of versatile clothing items "
             "that can be easily mixed and matched to create a variety of outfits. To establish your catalog," 
             " enter your current items, or choose a template to fill.", unsafe_allow_html=True)

    capsule_name = st.selectbox("Choose a capsule", ["Custom"] + available_capsules())

    st.header("Catalog your wardrobe")

    if capsule_name in CAPSULES:
        base = CAPSULES[capsule_name]
        catalog_key = base + "_catalog"
        catalog_file = "sample_data/" + catalog_key + ".csv"
        if catalog_key not in st.session_state:
            st.session_state[catalog_key] = pd.DataFrame(load_csv(catalog_file), columns=COLUMNS)

    else:
        catalog_key = "custom_catalog"
        if catalog_key not in st.session_state:
            st.session_state[catalog_key] = pd.DataFrame(columns=COLUMNS)

    if catalog_key + "_version" not in st.session_state:
        st.session_state[catalog_key + "_version"] = 0

    all_types = []
    for types in ITEM_TYPES.values():
        all_types += types

    catalog_columns = {"Item_Attire":   st.column_config.SelectboxColumn(label="Attire", options=ITEM_ATTIRES),
                       "Item_Category": st.column_config.SelectboxColumn(label="Category", options=ITEM_CATEGORIES, 
                                                                         required=True),
                       "Item_ID":       st.column_config.TextColumn(label="ID", disabled=True, alignment="center"),
                       "Item_Type":     st.column_config.SelectboxColumn(label="Type", options=all_types),
                       "Item_Color":    st.column_config.SelectboxColumn(label="Color", options=ITEM_COLORS),
                       "Item_Pattern":  st.column_config.SelectboxColumn(label="Pattern", options=ITEM_PATTERNS),
                       "Item_Brand":    st.column_config.TextColumn(max_chars=16, alignment="center")}

    editor_key = catalog_key + "_editor_" + str(st.session_state[catalog_key + "_version"])

    st.data_editor(st.session_state[catalog_key], hide_index=True, num_rows="dynamic",
                   column_config=catalog_columns, key=editor_key,
                   on_change=save_edits, args=(catalog_key, editor_key))

    details_columns = ["Item_Attire", "Item_Category", "Item_ID", "Item_Type", "Item_Color", "Item_Pattern"]
    catalog = st.session_state[catalog_key]
    incomplete = []
    for i in catalog.index[:-1]:
        for column in details_columns:
            if pd.isna(catalog.at[i, column]) or catalog.at[i, column] == "":
                incomplete.append(catalog.at[i, "Item_ID"])
                break
    if incomplete:
        st.warning("Missing details for: " + ", ".join(incomplete))

    rows = catalog.fillna("").to_dict("records")

    attires = []
    for row in rows:
        if row["Item_Attire"] in BASICS and row["Item_Attire"] not in attires:
            attires.append(row["Item_Attire"])

    for attire in attires:
        missing = missing_basics(rows, attire)
        total = sum(BASICS[attire].values())
        covered = total - sum(missing.values())
        if missing:
             with st.expander(attire +" basics: "+ str(covered) +" of "+ str(total) +" covered"):
                for category, count in missing.items():
                    st.write("Add "+ str(count) + " more " + category + "(s)")

    st.caption("Coming soon: " + ", ".join(coming_soon_capsules()))


#ANALYST TAB
with analyst_tab:
    st.markdown("<h3 style='text-align: center;'>Wardrobe Analyst</h3>", unsafe_allow_html=True)

    category_order = {}
    position = 0
    for category in ITEM_CATEGORIES:
        category_order[category] = position
        position += 1

    view = st.session_state[catalog_key].copy()
    view["Order"] = view["Item_Category"].map(category_order)
    view = view.sort_values(by=["Order", "Item_ID"])
    view = view.drop(columns="Order")

    st.subheader("Your catalog")
    st.dataframe(view, hide_index=True)


#STYLIST TAB
with stylist_tab:
    st.markdown("<h3 style='text-align: center;'>Wardrobe Stylist</h3>", unsafe_allow_html=True)
    st.info("Coming soon")


#TAILOR TAB
with tailor_tab:
    st.markdown("<h3 style='text-align: center;'>Wardrobe Tailor</h3>", unsafe_allow_html=True)
    st.info("Coming soon")