#Wardrobo Logic
#This file is the shared logic module of the Wardrobo application.


#IMPORT                                                                                                  
import csv                                                                                                    


#ATTRIBUTES, CONSTANTS, AND NAMING CONVENTIONS
COLORS = ["Red", "Pink", "Maroon", "Orange", "Yellow", "Green", "Olive Green", "Dark Green", "Blue", "Light Blue",
          "Navy Blue", "Violet", "Lavender", "Brown", "Tan", "Dark Tan", "Cream", "White", "Grey", "Charcoal Grey",
          "Black", "Multi-colored"]

PATTERNS = ["Solid", "Striped", "Checked", "Other"]                                              

CAPSULES = {"Male Businesswear": "male_business",                                                             
            "Female Businesswear": "female_business",                                                         
            "Male Activewear": None,                                                                          
            "Female Activewear": None,                                                                        
            "Male Casualwear": None,                                                                          
            "Female Casualwear": None}                                                                        

CATEGORIES = ["Top", "Bottom", "Belt", "Socks", "Shoes", "Accessory"]

COLUMNS = ["Item_ID", "Item_Type", "Item_Color", "Item_Pattern", "Item_Brand"]


#PHASE 3 CONSTANTS, THRESHOLDS, AND RULES
NEUTRALS = ["White","Cream","Grey","Charcoal Grey","Black","Navy Blue","Light Blue","Tan","Dark Tan","Brown"]

BASE_TOPS = ["Dress Shirt","Oxford Shirt","Dress Top","Blouse","Sweater"]

LAYER_TOPS = ["Sweater","Sport Coat","Suit Jacket"]

CLASHING_ITEMS = [("Suit Jacket", "Dress Trousers"),("Suit Jacket", "Chinos"),("Sport Coat", "Suit Trousers"),("Suit Jacket", "Skirt"),("Sweater", "Sweater")]

CLASHING_COLORS = [("Brown","Black"),("Cream","Yellow")]

GOTO_COLUMNS = ["goto_no","Top","Top2","Bottom","Belt",
                "Socks","Shoes","Accessory"]

FEEDBACK_COLUMNS = ["goto_no","Approved","Comment"]

TOP_MINIMUM = 3

ACCESSORY_MINIMUM = 3

#FUNCTIONS

#CSV Functions
#FUNCTION - LOAD CSV
def load_csv(filename):
    """Read a CSV file and return its rows as a list of dictionaries."""
    try:
        with open(filename, "r", encoding="utf-8-sig") as file:                                                
            reader = csv.DictReader(file)
            rows = []
            for row in reader:
                rows.append(row)
            return rows
    except FileNotFoundError:
        return []


#FUNCTION - WRITE CSV
def write_csv(filename, rows, columns, mode):
    """Write rows to a CSV file."""
    with open(filename, mode, newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=columns)
        if file.tell() == 0:                                                                                    
            writer.writeheader()                                                                               
        for row in rows:                                                                                       
            writer.writerow(row)                                                                                


#FUNCTION - COUNT WEARS
def count_wears(outfit_log):
    """Counts item frequency in outfit log."""
    wears = {}

    for outfit in outfit_log:
        for outfit_comp, item_id in outfit.items():
            if outfit_comp != "outfit_no" and item_id != "":
                wears[item_id] = wears.get(item_id, 0) + 1
    
    return wears

        
#FUNCTION - ITEM MATCHING
def item_match(piece_a, piece_b):
    """Checks catalog pieces against pairing rules."""

    color_a = piece_a["Item_Color"]
    color_b = piece_b["Item_Color"]
    type_a = piece_a["Item_Type"]
    type_b = piece_b["Item_Type"]
                                        
    if (type_a, type_b) in CLASHING_ITEMS or (type_b, type_a) in CLASHING_ITEMS:                                  
        return False

    if ((piece_a["Item_Category"] == "Belt" and piece_b["Item_Category"] == "Shoes") or                           
       (piece_a["Item_Category"] == "Shoes" and piece_b["Item_Category"] == "Belt")):
        return color_a == color_b

    if (color_a, color_b) in CLASHING_COLORS or (color_b, color_a) in CLASHING_COLORS:                            
        return False

    if color_a in NEUTRALS or color_b in NEUTRALS:                                                                
        return True
    if color_a == color_b and color_a != "Multi-colored":
        return True
    
    return False

        
#FUNCTION - IDENTIFY PIECE
def find_piece(catalog, item_id):
    """Return catalog piece associated with Item_ID"""
    for piece in catalog:
        if piece["Item_ID"] == item_id:
            return piece
    
    return None


#FUNCTION - RANK PIECE
def rank_piece(catalog, category, wears):
    """Return a category's Item_IDs, ranked by most worn."""                                  
    scores = {}
    
    for piece in catalog:
        item_id = piece["Item_ID"]
        
        if piece["Item_Category"] == category:
            scores[item_id] = wears.get(item_id, 0)
    
    return sorted(scores, key=scores.get, reverse=True)


#FUNCTION - MATCHING PIECE
def match_gate(candidate, chosen):
    """Ensure pieces adhere to matching rules."""
    for piece in chosen:
        if not item_match(candidate, piece):
            return False
    return True
        

#FUNCTION - BUILD OUTFIT
def build_outfit(top_id, catalog, wears, previous_bottom=""):
    """Build a Go-To outfit around a selected Top."""
    
    outfit = {"Top": top_id,
              "Top2": "",
              "Bottom":"",
              "Belt":"",
              "Socks":"",
              "Shoes":"",
              "Accessory":""}
    
    top = find_piece(catalog, top_id)
    
    if top is None:
        return None
    
    chosen = [top]
    
    for component in ["Bottom","Belt","Shoes","Socks","Top2","Accessory"]:
        
        category = component
        
        if component == "Top2":
            category = "Top"
            
        for item_id in rank_piece(catalog, category, wears):
            
            piece = find_piece(catalog, item_id)
            
            if piece is None:
                continue
            
            if item_id in outfit.values():
                continue
            
            if component == "Bottom" and item_id == previous_bottom:
                continue
            if component == "Accessory" and wears.get(item_id, 0) < ACCESSORY_MINIMUM:
                continue
            if component == "Top2" and piece["Item_Type"] not in LAYER_TOPS:
                continue
            
            if match_gate(piece, chosen):
                outfit[component] = item_id
                chosen.append(piece)
                break
        
        if component in ["Bottom","Belt","Shoes","Socks"] and outfit[component] == "":
            return None
    
    return outfit


#FUNCTION - GENERATE OUTFITS
def generate_outfits(catalog, wears, number):
    """Generates outfits from most-worn tops, returns as many as defined."""
    outfits = []
    tops = []
    
    for item_id in rank_piece(catalog, "Top", wears):
        piece = find_piece(catalog, item_id)

        if (piece["Item_Type"] in BASE_TOPS and wears.get(item_id, 0) >= TOP_MINIMUM):
            tops.append(item_id)
            
    previous_bottom = ""
    
    for top_id in tops:
        
        if len(outfits) >= number:
            break
        
        outfit = build_outfit(top_id, catalog, wears, previous_bottom)
        
        if outfit is not None:
            outfits.append(outfit)
            previous_bottom = outfit["Bottom"]
    
    return outfits


#Capsule Functions
#FUNCTION - AVAILABLE CAPSULES
def available_capsules():
    """Return the names of capsules that are built and ready to use."""
    available = []
    for capsule, file_base in CAPSULES.items():
        if file_base is not None:
            available.append(capsule)
    return available


#FUNCTION - COMING SOON CAPSULES
def coming_soon_capsules():
    """Return the names of capsules that are not built yet."""
    coming_soon = []
    for capsule, file_base in CAPSULES.items():
        if file_base is None:
            coming_soon.append(capsule)
    return coming_soon