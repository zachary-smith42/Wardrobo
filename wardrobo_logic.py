#Wardrobo Logic
#This file is the shared logic module of the Wardrobo application.


#IMPORT                                                                                                  
import csv                                                                                                    


#ATTRIBUTES, CONSTANTS, AND NAMING CONVENTIONS
COLUMNS = ["Item_Attire", "Item_ID", "Item_Category", "Item_Type", "Item_Color", "Item_Pattern", "Item_Brand"]

LOG_COLUMNS = ["Outfit_No","Date", "Top", "Top2", "Bottom", "Socks", "Shoes", "Accessory1", "Accessory2", "Accessory3", "Comment"]

SLOTS = ["Top", "Top2", "Bottom", "Socks", "Shoes", "Accessory1", "Accessory2", "Accessory3"]

SLOT_LABELS = {"Top2": "Layer", "Accessory1": "Accessory 1", "Accessory2": "Accessory 2", "Accessory3": "Accessory 3"}

ITEM_ATTIRES = ["Active", "Business", "Casual", "Lounge", "Formal"]

ITEM_CATEGORIES = ["Top", "Bottom", "Dress", "Coat", "Socks", "Shoes", "Accessory", "Hat"]

ITEM_TYPES = {
    "Top": ["Dress Shirt", "Oxford Shirt", "Button-Down Shirt", "Flannel Shirt", "Camp Shirt", "Polo Shirt",
            "T-Shirt", "Henley", "Tank Top", "Camisole", "Blouse", "Dress Top", "Bodysuit",
            "Crop Top", "Turtleneck", "Sweater", "Cardigan", "Sweater Vest", "Vest", "Waistcoat",
            "Hoodie", "Sweatshirt", "Querter-Zip", "Sport Coat", "Blazer", "Suit Jacket", "Tuxedo Jacket",
            "Athletic Top", "Sports Bra"],
    "Bottom": ["Dress Trousers", "Suit Trousers", "Tuxedo Trousers", "Chinos", "Jeans", "Corduroys",
               "Cargo Pants", "Wide-Leg Pants", "Capris", "Leggings", "Joggers", "Shorts", "Athletic Shorts", 
               "Skirt", "Mini Skirt", "Pencil Skirt", "Midi Skirt"],
    "Dress": ["Sheath Dress", "Shift Dress", "Wrap Dress", "A-Line Dress", "Shirt Dress", "Sweater Dress",
              "Sundress", "Midi Dress", "Maxi Dress", "Cocktail Dress", "Jumpsuit",
              "Romper", "Overalls"],
    "Coat": ["Overcoat", "Trench Coat", "Peacoat", "Parka", "Puffer Jacket", "Rain Jacket", "Windbreaker",
             "Denim Jacket", "Leather Jacket", "Bomber Jacket", "Field Jacket", "Fleece", "Softshell Jacket"],
    "Socks": ["Dress Socks", "Casual Socks", "Athletic Socks", "No-Show Socks", "Wool Socks",
              "Knee-High Socks", "Tights", "Pantyhose", "Stockings"],
    "Shoes": ["Dress Shoes", "Oxfords", "Derbies", "Loafers", "Monk Straps", "Boat Shoes", "Chelsea Boots",
              "Chukka Boots", "Ankle Boots", "Knee-High Boots", "Work Boots", "Hiking Boots", "Rain Boots",
              "Sneakers", "Running Shoes", "Athletic Shoes", "Pumps", "Heels", "Flats", "Mules", "Wedges",
              "Sandals"],
    "Accessory": ["Dress Belt", "Casual Belt", "Necktie", "Bow Tie", "Scarf", "Gloves", "Watch", "Sunglasses", 
                  "Necklace", "Earrings", "Bracelet", "Ring", "Hair Accessory", "Ascot", "Neck Scarf"],
    "Hat": ["Baseball Cap", "Beanie", "Sun Hat","Beret"],
}

ITEM_COLORS = ["White", "Black", "Grey", "Navy Blue", "Blue", "Red", "Burgundy", "Maroon", "Pink", "Coral",
               "Orange", "Yellow", "Mustard", "Gold", "Green", "Olive Green", "Dark Green", "Mint", "Teal",
               "Light Blue", "Violet", "Purple", "Lavender", "Brown", "Dark Tan", "Tan", "Khaki", "Beige", 
               "Cream", "Charcoal Grey", "Silver", "Multi-colored"]

ITEM_PATTERNS = ["Solid", "Striped", "Pinstripe", "Checked", "Plaid", "Polka Dot", "Floral", "Chaotic",
                 "Graphic", "Other"]                                             

CAPSULES = {"Male": "male", "Female": "female", "Superman": "superman"}                                                                        


#PHASE 3 CONSTANTS, THRESHOLDS, AND RULES
NEUTRALS = ["White","Cream","Grey","Charcoal Grey","Black","Navy Blue","Light Blue","Tan","Dark Tan","Brown",
            "Khaki", "Beige"]

BASE_TOPS = ["Dress Shirt", "Oxford Shirt", "Polo Shirt", "T-Shirt", "Henley", "Tank Top",
             "Blouse", "Dress Top", "Camisole"]

LAYER_TOPS = ["Sweater", "Cardigan", "Hoodie", "Quarter-Zip", "Sport Coat",
              "Suit Jacket", "Blazer", "Sweater", "Vest", "Sweater Vest", "Waistcoat", "Tuxedo Jacket"]

CLASHING_ITEMS = [("Suit Jacket", "Dress Trousers"),("Suit Jacket", "Chinos"),("Sport Coat", "Suit Trousers"),
                  ("Suit Jacket", "Skirt"),("Sweater", "Sweater"),("Suit Jacket", "Jeans"),("Suit Jacket", "Shorts"),
                  ("Blazer", "Athletic Shorts"),("Hoodie", "Suit Trousers"),("Tank Top", "Suit Jacket"),
                  ("Sport Coat", "Joggers")]

CLASHING_COLORS = [("Brown","Black"),("Cream","Yellow")]

BASICS = {"Business": {"Top": 4, "Bottom": 2, "Socks": 3, "Shoes": 1}}

GOTO_COLUMNS = ["goto_no"] + SLOTS

FEEDBACK_COLUMNS = ["goto_no","Approved","Comment"]

TOP_MINIMUM = 3

ACCESSORY_MINIMUM = 3


#PHASE 4 CONSTANTS
#WARDROBO+ (TAILOR) CONSTANTS
TAILOR_COLUMNS = ["Item_ID", "Size_System", "Item_Size", "Item_Fit", "Fit_Feel",
                  "Wash_Method", "Dry_Method", "Wears_Per_Wash", "Wears_Since_Wash",
                  "Laundry_Status", "Last_Washed", "Purchase_Price", "Item_Condition"]

SIZE_SYSTEMS = ["Letter", "Numeric", "Waist/Inseam", "Neck/Sleeve", "Shoe (US)", "Shoe (EU)", "One Size"]

LETTER_SIZES = ["XXS", "XS", "S", "M", "L", "XL", "XXL", "XXXL"]

FITS = ["Slim", "Tailored", "Regular", "Relaxed", "Oversized"]

FIT_FEELS = ["Too Small", "Snug", "Just Right", "Loose", "Too Big"]

WASH_METHODS = ["Machine Cold", "Machine Warm", "Machine Hot", "Hand Wash", "Dry Clean Only", "Spot Clean"]

DRY_METHODS = ["Tumble Low", "Tumble Medium", "Hang Dry", "Lay Flat", "Do Not Dry"]

LAUNDRY_STATUSES = ["Clean", "Worn", "In Hamper", "Washing", "At Cleaner"]

ITEM_CONDITIONS = ["New", "Good", "Worn", "Needs Repair", "Retire"]

WEARS_PER_WASH = {"Top": 1, "Bottom": 3, "Dress": 1, "Coat": None,
                  "Socks": 1, "Shoes": None, "Accessory": None, "Hat": None}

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


#FUNCTION - DEFINE NEXT ID
def next_item_id(catalog, category):
    """define Item_ID for user editting."""
    prefix = category[:3].lower()
    highest = 0
    for row in catalog:
        if row["Item_ID"].startswith(prefix):
            digits = row["Item_ID"][3:]
            if digits.isdigit():
                number = int(digits)
                if number > highest:
                    highest = number
    return prefix + str(highest + 1).zfill(2).zfill(2)
            

#FUNCTION - COUNT WEARS
def count_wears(outfit_log):
    """Counts item frequency in outfit log."""
    wears = {}

    for outfit in outfit_log:
        for outfit_comp, item_id in outfit.items():
            if outfit_comp in SLOTS and item_id != "":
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

    if (("Belt" in piece_a["Item_Type"] and piece_b["Item_Category"] == "Shoes") or                           
       (piece_a["Item_Category"] == "Shoes" and "Belt" in piece_b["Item_Type"])):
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
              "Socks":"",
              "Shoes":"",
              "Accessory1":"",
              "Accessory2":"",
              "Accessory3":""}
    
    top = find_piece(catalog, top_id)
    
    if top is None:
        return None
    
    chosen = [top]
    
    for component in ["Bottom","Shoes","Socks","Top2","Accessory1","Accessory2","Accessory3"]:
        
        category = component

        if component in ["Accessory1", "Accessory2", "Accessory3"]:
            category = "Accessory"
        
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
            if category == "Accessory" and wears.get(item_id, 0) < ACCESSORY_MINIMUM:
                continue
            if component == "Top2" and piece["Item_Type"] not in LAYER_TOPS:
                continue
            if "Belt" in piece["Item_Type"]:
                has_belt = False
                for assembly in chosen:
                    if "Belt" in assembly["Item_Type"]:
                        has_belt = True
                if has_belt:
                    continue




            
            if match_gate(piece, chosen):
                outfit[component] = item_id
                chosen.append(piece)
                break
        
        if component in ["Bottom","Shoes","Socks"] and outfit[component] == "":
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


#FUNCTION - MISSING BASICS
def missing_basics(catalog, attire):
    """Return how many more items each category needs to meet the attire's basics."""
    counts = {}
    for row in catalog:
        if row["Item_Attire"] == attire:
            counts[row["Item_Category"]] = counts.get(row["Item_Category"], 0) + 1

    missing = {}
    for category, minimum in BASICS[attire].items():
        have = counts.get(category, 0)
        if have < minimum:
            missing[category] = minimum - have
    return missing

test_log = [{"Outfit_No": "1", "Date": "12/16/2026", "Top": "ds01", "Top2": "", "Bottom": "dt01", "Comment": "bday"},
            {"Outfit_No": "2", "Date": "12/17/2026", "Top": "ds01", "Top2": "sw01", "Bottom": "ch03", "Comment": ""}]
print(count_wears(test_log))