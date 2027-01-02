#Wardrobo - Streamlit Web App
#Web front end for Wardrobo. All wardrobe logic in wardrobo_logic.py


#IMPORTS
import streamlit as st
import pandas as pd
from wardrobo_logic import BASICS, CAPSULES, COLUMNS, LOG_COLUMNS, SLOTS, SLOT_LABELS, ITEM_ATTIRES, LAYER_TOPS, ITEM_CATEGORIES, ITEM_COLORS, ITEM_PATTERNS, ITEM_TYPES, available_capsules, coming_soon_capsules, load_csv, next_item_id, missing_basics, count_wears, generate_outfits

#PAGE SETUP
st.set_page_config(page_title="Wardrobo", page_icon="👔", layout="wide")

st.markdown("""
<style>
h1, h2, h3 { text-align: center; }
[data-testid="stMarkdown"] p { text-align: center; }
.stTabs [role="tablist"] { justify-content: center; }
[data-testid="stMetric"] { text-align: center; }
[data-testid="stMetricLabel"], [data-testid="stMetricValue"] { display: flex; justify-content: center; }
[data-testid="stMetricLabel"] p { font-size: 1.6rem; }
[data-testid="stMetricValue"] { font-size: 1.2rem; }
[data-testid="stFullScreenFrame"]:has([data-testid="stImage"]) { display: flex; justify-content: center; }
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


#FUNCTION - FIT COLUMNS
def fit_columns(table, cap=220):
    """Return column settings sized to each column's longest, with a cap"""
    settings = {}
    for column in table.columns:
        longest = len(str(column))
        for value in table[column].fillna(""):
            longest = max(longest, len(str(value)))
        width = min(longest * 7 + 20, cap)
        settings[column] = st.column_config.TextColumn(width=width)
    return settings

st.image("assets/wardrobo_logo.svg", width=220)
st.title("Wardrobo", anchor=False)
st.markdown("*Your personal wardrobe robot.*")
st.markdown("Catalog what you own, record what you wear, and optimize your wardrobe to its full potential!")
st.caption("New here? Start in **Builder**, then move left to right through the tabs.")

builder_tab, analyst_tab, stylist_tab, tailor_tab = st.tabs(["Builder", "Analyst", "Stylist", "Tailor"])

#BUILDER TAB
with builder_tab:
    st.header("Wardrobe Builder")
    st.markdown("The best wardrobes aren't the biggest. They're the most **versatile**, "
                "where most pieces work with most other pieces.")
    st.write("")
    st.markdown("A **capsule wardrobe** is a small set of versatile pieces that mix and match into many outfits. "
                "Pick a sample capsule to explore, or choose **Custom** to build your own from scratch.")

    with st.expander("Why variety matters"):
        st.markdown("**Combinations multiply.** 5 tops, 3 bottoms and 2 pairs of shoes make up to 30 outfits. "
                    "Add one more bottom, and that jumps to 40. Each new piece that works with the others "
                    "adds many outfits, not just one.")
        st.markdown("**Neutrals** are the foundation. White, grey, navy, tan and black go with almost anything. "
                    "Build most of your wardrobe from them, then add a few colors you love as accents.")
        st.markdown("Mix in **patterns** and **fabrics**, but not too many. For example, a striped shirt or a checked "
                    "pair of trousers adds an exciting flair as long as the rest of the outfit stays simple.")
        st.markdown("**Layers** stretch everything further. For example, a sweater can turn one outfit into two, "
                    "and carries your wardrobe across **seasons**.")
        st.markdown("**Cover the basics.** Every outfit needs a top, a bottom, socks and shoes. A gap in one category "
                    "limits every outfit you can build. The more varied and complete your catalog, the more outfits " 
                    "Wardrobo's **Stylist** can build for you.")
    
    left, middle, right = st.columns([1, 1, 1])
    with middle:
        capsule_name = st.selectbox("Choose a capsule", ["Custom"] + available_capsules(),
                                    help="Sample capsules come pre-filled so you can try every feature right away.")
    st.subheader("Catalog")
    st.markdown("Click **+** to add an item, pick its details from the dropdowns, and Wardrobo assigns the ID. "
                "To remove an item, tick its row and press delete.")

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
                       "Item_ID":       st.column_config.TextColumn(label="ID", disabled=True),
                       "Item_Type":     st.column_config.SelectboxColumn(label="Type", options=all_types),
                       "Item_Color":    st.column_config.SelectboxColumn(label="Color", options=ITEM_COLORS),
                       "Item_Pattern":  st.column_config.SelectboxColumn(label="Pattern", options=ITEM_PATTERNS),
                       "Item_Brand":    st.column_config.TextColumn(max_chars=16)}

    editor_key = catalog_key + "_editor_" + str(st.session_state[catalog_key + "_version"])

    st.data_editor(st.session_state[catalog_key], hide_index=True, num_rows="dynamic",
                   column_config=catalog_columns, key=editor_key,
                   on_change=save_edits, args=(catalog_key, editor_key))

    details_columns = ["Item_Attire", "Item_ID", "Item_Category", "Item_Type", "Item_Color", "Item_Pattern"]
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

    st.markdown("**Is the Catalog complete?** Head to the **Analyst** tab to start recording what you wear.")


#ANALYST TAB
with analyst_tab:
    st.header("Wardrobe Analyst")
    st.markdown("Your catalog shows what you own. Your outfit log shows what you *actually* wear, "
                "and that's where the insights will come from.")

    category_order = {}
    position = 0
    for category in ITEM_CATEGORIES:
        category_order[category] = position
        position += 1

    view = st.session_state[catalog_key].copy()
    view["Order"] = view["Item_Category"].map(category_order)
    view = view.sort_values(by=["Order", "Item_ID"])
    view = view.drop(columns="Order")

    st.subheader("Catalog")
    st.dataframe(view, hide_index=True, column_config=fit_columns(view))

    log_key = catalog_key.replace("_catalog", "_outfit_log")
    if log_key not in st.session_state:
        st.session_state[log_key] = pd.DataFrame(load_csv("sample_data/" + log_key + ".csv"),
                                                 columns=LOG_COLUMNS, dtype="object")

    catalog_rows = st.session_state[catalog_key].fillna("").to_dict("records")

    layer_tops = []
    items_by_category = {}

    for row in catalog_rows:
        category = row["Item_Category"]
        item_id = row["Item_ID"]
        if row["Item_Type"] in LAYER_TOPS:
            layer_tops.append(row["Item_ID"])
        
        if category not in items_by_category:
            items_by_category[category] = []
        items_by_category[category].append(item_id)

    name_counts = {}
    for row in catalog_rows:
        name = row["Item_Color"] + " " + row["Item_Type"]
        name_counts[name] = name_counts.get(name, 0) + 1

    descriptions = {"": "(none)"}
    for row in catalog_rows:
        name = row["Item_Color"] + " " + row["Item_Type"]
        if name_counts[name] > 1:
            name = name + " (" + row["Item_ID"] + ")"
        descriptions[row["Item_ID"]] = name

    names = descriptions.copy()
    del names[""]

    log_view = st.session_state[log_key].copy()
    log_view[SLOTS] = log_view[SLOTS].replace(names)

    st.write("")
    st.subheader("Outfit Log")

    log_view = log_view.rename(columns=SLOT_LABELS)
    log_columns = {"Outfit_No": st.column_config.TextColumn("No.", width=45),
                   "Date": st.column_config.TextColumn(width=95)}


    st.dataframe(log_view, hide_index=True, column_config=fit_columns(log_view), width="content")

    st.write("")
    st.subheader("Enter an Outfit")
    st.markdown("Log each outfit as you wear it. Top, Bottom, Socks and Shoes are required; "
                "Layer and Accessories are optional.")

    with st.form("Log_Outfit", clear_on_submit=True):
        outfit_date = st.date_input("Date")
        picks = {}
        for slot in SLOTS:            
            if slot == "Top2":
                options = [""] + layer_tops
            elif slot in ["Accessory1", "Accessory2", "Accessory3"]:
                options = [""] + items_by_category.get("Accessory", [])
            else:
                options = [""] + items_by_category.get(slot, [])

            picks[slot] = st.selectbox(SLOT_LABELS.get(slot, slot), options, format_func=descriptions.get, key=slot)
        comment = st.text_input("Comment", key="log_comment")
        submitted = st.form_submit_button("Log Outfit")

        if submitted:
            missing = []
            for slot in ["Top", "Bottom", "Socks", "Shoes"]:
                if picks[slot] == "":
                    missing.append(slot)

            if missing:
                st.error("Please choose: " + ", ".join(missing))
            elif picks["Top2"] != "" and picks["Top2"] == picks["Top"]:
                st.error("Top and Layer can't be the same item.")
            else:
                log = st.session_state[log_key]

                highest = 0
                for number in log["Outfit_No"]:
                    if str(number).isdigit() and int(number) > highest:
                        highest = int(number)

                new_row = {"Outfit_No": str(highest + 1),
                        "Date": outfit_date.strftime("%m/%d/%Y"),
                        "Comment": comment}
                for slot, item_id in picks.items():
                    new_row[slot] = item_id

                st.session_state[log_key] = pd.concat([log, pd.DataFrame([new_row])], ignore_index=True)
                st.rerun()

    log_rows = st.session_state[log_key].fillna("").to_dict("records")
    wears = count_wears(log_rows)

    st.write("")
    st.subheader("Wardrobe Analysis")
    st.write("")
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Outfits Logged", len(log_rows))
    col2.metric("Distinct Items Worn", len(wears))

    if wears:
        highest = max(wears.values())
        top_items = []
        for item_id, count in wears.items():
            if count == highest:
                top_items.append(descriptions.get(item_id, item_id))
        top_text = " & ".join(top_items)
        col3.metric("Most Worn Item", top_text + " (" + str(highest) + " wears)")
    else:
        col3.metric("Most Worn Item", "(none)")

    never_worn = []
    for row in catalog_rows:
        if row["Item_ID"] not in wears and row["Item_ID"] != "":
            never_worn.append(row["Item_ID"])

    st.write("")   
    st.subheader("Never Worn")
    if never_worn:
        for item_id in never_worn:
            st.write(descriptions.get(item_id, item_id))
    else:
        st.success("You've worn everything in your catalog!")

        
    least_worn = sorted(wears, key=wears.get)[:3]
    st.write("")
    st.subheader("Least Worn")
    for item_id in least_worn:
        word = "wear"
        if wears[item_id] != 1:
            word = "wears"
        st.write(descriptions.get(item_id, item_id) + " (" + str(wears[item_id]) + " " + word + ")")

    st.write("")
    st.subheader("Phase Summary")
    if wears:
        coverage = round(len(wears) / len(catalog_rows) * 100)

        least_names = []
        for item_id in least_worn:
            least_names.append(descriptions.get(item_id, item_id))
        
        if len(top_items) > 1:
            go_to_sentence = "Your go-to pieces are the **" + top_text + "**, each worn " + str(highest) + " times. "
        else:
            go_to_sentence = "Your go-to piece is the **" + top_text + "**, worn " + str(highest) + " times. "

        outfit_word = "outfits"
        if len(log_rows) == 1:
            outfit_word = "outfit"

        summary = ("You've logged **" + str(len(log_rows)) + outfit_word + "**, wearing **" + str(len(wears)) + 
                   " of your " + str(len(catalog_rows)) + " items** (" + str(coverage) + "% of your catalog). " 
                   + go_to_sentence)

        summary = summary + "Your least-worn pieces are the " + ", ".join(least_names) + ". "

        if never_worn:
            summary = (summary + str(len(never_worn)) + " items haven't been worn yet. Pieces you never reach for "
                       + "are worth a second look: try styling them differently, or consider letting them go. ")
        else:
            summary = summary + "You've worn everything in your catalog. Nice work! "

        summary = summary + "The more outfits you log, the smarter your insights and suggestions become."
        st.markdown(summary)
    else:
        st.markdown("Log a few outfits above, and your summary will appear here. "
                    "The more outfits you log, the smarter your insights and suggestions become.")

    st.write("")
    st.markdown("You can continue to add entries to the Outfit Log and refresh the app to see updated insights. "
                "If you are ready to continue, head to the **Stylist** tab to get outfit recommendations.")

#STYLIST TAB
with stylist_tab:
    st.header("Wardrobe Stylist")
    st.markdown("Wardrobo builds outfits around the tops you wear most, following color and pairing rules "
                "so every piece works together.")
    st.caption("Approve the outfits you love to save them as Go-Tos. Your comments help you remember why.")

    number = st.slider("How many outfits?", 1, 7, 3, help="Wardrobo suggests one outfit per frequently worn top,"
                       " so more history means more options.")

    if st.button("Suggest outfits"):
        st.session_state["suggestions"] = generate_outfits(catalog_rows, wears, number)

    suggestions = st.session_state.get("suggestions", [])

    if "suggestions" in st.session_state and not suggestions:
        st.info("Log more outfits to get suggestions")

    for outfit_number, outfit in enumerate(suggestions, start=1):

        status = outfit.get("Status", "")
        mark = ""
        if status == "Yes":
            mark = "✅ "
        elif status == "No":
            mark = "❌ "

        with st.expander(mark + "Outfit " + str(outfit_number) + ": " + descriptions.get(outfit["Top"], outfit["Top"]), 
                         expanded=(outfit_number == 1)):

            feedback_key = catalog_key.replace("_catalog", "_feedback")
            if feedback_key not in st.session_state:
                st.session_state[feedback_key] = pd.DataFrame(columns=SLOTS + ["Approved", "Comment"], dtype="object")
            
            for slot in SLOTS:
                item_id = outfit[slot]
                if item_id != "":
                    st.write(SLOT_LABELS.get(slot, slot) + ": " + descriptions.get(item_id, item_id))
            
            if status == "":
                comment = st.text_input("Comment", key="comment_" + str(outfit_number))
                left, approve_col, reject_col, right = st.columns([3, 1, 1, 3])
                decision = ""
                if approve_col.button("Approve", key="approve_" + str(outfit_number)):
                    decision = "Yes"
                if reject_col.button("Reject", key="reject_" + str(outfit_number)):
                    decision = "No"
                if decision != "":
                    new_row = dict(outfit)
                    new_row["Approved"] = decision
                    new_row["Comment"] = comment
                    st.session_state[feedback_key] = pd.concat([st.session_state[feedback_key],
                                                                pd.DataFrame([new_row])], ignore_index=True)
                    outfit["Status"] = decision
                    st.rerun()
            else:
                st.write("Approved" if status == "Yes" else "Rejected")

#TAILOR TAB
with tailor_tab:
    st.header("Wardrobe Tailor")
    st.markdown("**Coming with Wardrobo+:** sizes and fit, laundry tracking, care instructions, cost per wear, "
                "and smart suggestions for what to add next.")