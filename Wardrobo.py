#ZachSmithHomework9.py                                                                                        #comment point                                     text limit
#Programming with Python Final Project

#Wardrobo (Wardrobe-Robot), Beta
#The purpose of this application is to help the user catalog, analyze, and optimize their wardrobe.

#MODULE(S)                                                                                                    #csv is a module containing reader,
import csv                                                                                                    #DictReader, writer, and DictWriter


#ATTRIBUTES, CONSTANTS, AND NAMING CONVENTIONS
COLORS = ["Red", "Pink", "Maroon", "Orange", "Yellow", "Green", "Olive Green", "Dark Green", "Blue", "Light Blue",
          "Navy Blue", "Violet", "Lavender", "Brown", "Tan", "Dark Tan", "Cream", "White", "Grey", "Charcoal Grey",
          "Black", "Multi-colored"]

PATTERNS = ["Solid", "Striped", "Checked", "Other"]                                              

CAPSULES = {"Male Businesswear": "male_business",                                                             #capsule, file_base
            "Female Businesswear": "female_business",                                                         #capsule, file_base
            "Male Activewear": None,                                                                          #not built
            "Female Activewear": None,                                                                        #not built
            "Male Casualwear": None,                                                                          #not built
            "Female Casualwear": None}                                                                        #not built

CATEGORIES = ["Top", "Bottom", "Belt", "Socks", "Shoes", "Accessory"]

COLUMNS = ["Item_ID", "Item_Type", "Item_Color", "Item_Pattern", "Item_Brand"]

APP_WIDTH = 153

MENU_INDENT_A = 44

MENU_INDENT_B = 57

MENU_INDENT_C = 64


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

#User Functions
#FUNCTION - GET YES NO
def get_yes_no(prompt, indent=MENU_INDENT_B):
    """Solicits a repeatable yes/no input code with easy error handling."""
    print(prompt)
    
    while True:                                                                                                #runs until Y or N is entered
        response = input("\n"+" "*MENU_INDENT_C+" Y / N : ")
        response = response.strip().lower()
            
        if response in ["y", "yes"]:
            return True                                                                                        #True = 1
        elif response in ["n", "no"]:
            return False                                                                                       #False = 0
        else:
            print("\n")
            print(("Please enter Y or N (Yes or No):").center(APP_WIDTH))                                      #loop message


#FUNCTION - GET CHOICE                                                                                         #prompt, options, indent to center
def get_choice(prompt, options, indent=MENU_INDENT_B):
    """Solicits a repeatable choice input code with easy error handling."""
    print(prompt)
    for number, option in enumerate(options, start=1):
        print(" "*indent+str(number)+".  "+option)
    
    while True:
        try:
            choice = int(input("\n\n"+" "*indent+"Make a selection (#): "))
            
            if 1 <= choice <= len(options):
                return options[choice - 1]                                                                     #because choice 1 is index 0
            
            print("\n")
            print(" "*MENU_INDENT_A+("Please enter a number from the list."))
            
        except ValueError:
                print("\n")
                print(("Please enter a number from the list.").center(APP_WIDTH))
                
                
#FUNCTION - PRESS ENTER
def press_enter(next_step):
    """Ask user press Enter to advance."""                                                                     #true launch
    message = "Press  -Enter-  to "+next_step
    print("\n")
    input(message.center(APP_WIDTH))
    
    
#CSV Functions
#FUNCTION - LOAD CSV
def load_csv(filename):
    """Read a CSV file and return its rows as a list of dictionaries."""
    try:
        with open(filename, "r", encoding="utf-8-sig") as file:                                                #utf-8-sig - catalog designed in Excel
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
        if file.tell() == 0:                                                                                    #if the cursor is at the 0th index, writes fieldnames so 
            writer.writeheader()                                                                                #new rows don't repeat the header,then for every row, 
        for row in rows:                                                                                        #writes each dict as one csv line
            writer.writerow(row)                                                                                


#Message Functions
#FUNCTION - WELCOME MESSAGE (print)
def welcome():
    """Display the Wardrobo welcome message."""
    print("+"+"-"*151+"+")                                                                                      #builds the Wardrobo title and introduces and explains app
    print("|"+" "*151+"|")                                                                     
    print("|    "+" "*MENU_INDENT_C+("WARDROBO  - Beta")+" "*MENU_INDENT_C+"   |")
    print("|"+" "*151+"|")
    print("+"+"-"*151+"+")
    print("\n")
    print(("Welcome to Wardrobo, your personal Wardrobe Robot!").center(APP_WIDTH))   
    print("\n")
    print(("Wardrobo is designed to help you catalog, analyze, and optimize your wardrobe,").center(APP_WIDTH))
    print(("covering Activewear, Businesswear, and Casualwear capsules for men and women.").center(APP_WIDTH))


#FUNCTION - INTRO TO ROLES (print)
def intro_roles():                                                                                              #introduces Wardrobo roles
    """Display the Wardrobo introduction."""
    print("\n")
    print(("There are three phases of this app, each named for").center(APP_WIDTH))
    print(("the roles you'll assume managing your wardrobe:").center(APP_WIDTH))
    print("\n")
    print((">>- Wardrobe Builder -<<").center(APP_WIDTH))                      
    print("\n")
    print((">>- Wardrobe Analyst -<<").center(APP_WIDTH))
    print("\n")
    print((">>- Wardrobe Stylist -<<").center(APP_WIDTH))
    print("\n")
    print(("In the first phase of this app, you will choose and catalog").center(APP_WIDTH))
    print(("your desired capsule wardrobe, noting relevant item details.").center(APP_WIDTH))


#FUNCTION - INTRO TO BUILDER
def intro_builder():                                                                                            #introduces Wardrobo Builder
    """Explain the Wardrobe Builder's responsibilities."""
    print("\n\n\n\n\n")
    print(("Hello Wardrobe Builder!").center(APP_WIDTH)+"\n")                   
    print(("Your first responsibility is to find and purchase, if necessary, all").center(APP_WIDTH))
    print(("of the capsule's items in the approproate size and condition.").center(APP_WIDTH)+"\n")
    print(("Your second responsibility is to accurately record the color, patter, and").center(APP_WIDTH))
    print(("brand of each item. Listed together, the entries become your wardrobe.").center(APP_WIDTH)+"\n")
    print(("You've got this! Choose a capsule to get started.").center(APP_WIDTH))


#FUNCTION - WRAP BUILDER
def wrap_builder():
    """Transition from Builder to Analyst."""
    print(("\n"+("Great work! This chart is full of useful wardrobe data.").center(APP_WIDTH)))
    print("\n")
    print(("\n\n"+("In the second phase of this app, you will record outfits and analyze").center(APP_WIDTH)))
    print(("your wardrobe for trends, gaps, and improvement opportunities.").center(APP_WIDTH))
    
#FUNCTION - INTRO TO ANALYST
def intro_analyst():                                                                                            #introduces Wardrobo Analyst
    """Explain the Wardrobe Analyst's responsibilities."""    
    print("\n\n\n\n\n")
    print(("Hello Wardrobe Analyst!").center(APP_WIDTH)+"\n")
    print(("Your first responsibility is record businesswear outfits that you have,").center(APP_WIDTH))
    print(("arranged. You may enter outfits logs as often as you would like.").center(APP_WIDTH)+"\n")
    print(("Your second responsibility is to analyze your wardrobe utilization,").center(APP_WIDTH))
    print(("identifying usage trends and opportunities for improvement.").center(APP_WIDTH)+"\n")
    print(("Use the chart for reference when you record your outfit log entries.").center(APP_WIDTH))


#FUNCTION - WRAP ANALYST
def wrap_analyst():
    """Transition from Builder to Analyst."""
    print("\n")
    print(("Excellent- you've identified opportunities for improving your wardrobe efficiency.").center(APP_WIDTH))
    print("\n")
    print(("In the next phase of this app, you will use your wardrobe data").center(APP_WIDTH))
    print(("to generate compatible outfits for single or multi-day plans.").center(APP_WIDTH))
    
    
#FUNCTION - INTRO TO STYLIST
def intro_stylist():                                                                                            #introduces Wardrobo Stylist
    """Explain the Wardrobe Stylist's responsibilities."""
    print("\n\n\n\n\n")
    print(("Hello Wardrobe Stylist!").center(APP_WIDTH)+"\n")
    print(("Your first responsibility is to generate Go-To outfits based on your wear history.").center(APP_WIDTH)+"\n")
    print(("Your second responsibility is to approve outfits you like,").center(APP_WIDTH))
    print(("and provide feedback on outfits you do not like.").center(APP_WIDTH))

#FUNCTION - WRAP APP
def wrap_app():
    """Wrap Stylist and end application"""
    print("\n\n"+("Congratulations! You've built, analyzed, and optimized your wardrobe!").center(APP_WIDTH)+"\n")
    print(("Check back at a later date for more and expanded capsules!").center(APP_WIDTH)+"\n")
    print(("Thank you for using Wardrobo!").center(APP_WIDTH)+"\n")
    

#Wardrobe Functions
#FUNCTION - CHOOSE CAPSULE
def choose_capsule():
    """Select an available capsule to apply to your wardrobe."""
    available = []                                                                                              #creates empty list
    coming_soon = []    
    for capsule, file_base in CAPSULES.items():
        if file_base is None:
            coming_soon.append(capsule)                                                                         #fills empty list with 'None' values
        else:
            available.append(capsule)
            
    print("\n\n")
    print(("XX"+"_"*MENU_INDENT_A+"CAPSULES"+"_"*MENU_INDENT_A+"XX").center(APP_WIDTH))
    print("\n")
    
    print(("In fashion, a 'capsule' is collection of versatile clothing items that").center(APP_WIDTH))
    print(("can be easily mixed and matched to create a variety of outfits").center(APP_WIDTH))
    print("\n"+("Being that this is the app's Beta, the only capsule").center(APP_WIDTH))
    print(("currently available is  'Male Businesswear'\n\n").center(APP_WIDTH))
    print((" "*MENU_INDENT_B+"Available:")+"\n")
    
    for name in available:
        print((" "*MENU_INDENT_B+"- "+name+"\n").ljust(MENU_INDENT_B))
        
    print("\n"+("\n"+" "*MENU_INDENT_B+"Coming soon:\n"))
    for name in coming_soon:
        print((" "*MENU_INDENT_B+"- "+name+"\n").ljust(MENU_INDENT_B))
    
    chosen_name = get_choice("\n"+" "*MENU_INDENT_B+("Choose a capsule:".ljust(61)+"\n"), available)
    
    return CAPSULES[chosen_name]
    

#FUNCTION - DISPLAY FULL TABLE
def print_table(columns, rows):                                                                               #builds borders
    """Display formatted table."""
    
    border = "+"+("-"*18+"+")*len(columns)                                                                    #print a top border
    print(border.center(APP_WIDTH))
    
    header = "|"
    for column in columns:                                                                                    #place a '|', and for each column
        header += " "+column.center(16)+" |"                                                                  #in columns, print its value, centered 
    
    print(header.center(APP_WIDTH))                                                                           #on 16 spaces, and ' |'
    print(border.center(APP_WIDTH))
    
    for row in rows:                                                                                          #builds border for cells
        line = "|"                                                                                            #centers values on 16 spaces
        for value in row:                                     
            line += " "+str(value).center(16)+" |"            
        print(line.center(APP_WIDTH))
        
    print(border.center(APP_WIDTH))                                                                           #print a bottom border
    
    
#FUNCTION - SHOW CATALOG
def show_catalog(catalog):
    """Display catalog, showing empty cells as _____"""
    rows = []
    
    for item in catalog:
        row = []
        for column in COLUMNS:
            value = item.get(column, "")     
            if value == "":                                                                                   #replaces empty cells with blank cells
                value = "_____"   
        
            row.append(value)
        rows.append(row)
    
    print_table(COLUMNS, rows)


#FUNCTION - ITEM DETAIL SELECTION
def ask_item_details(item):
    """Record item color, pattern, and manufacturer."""
    show_catalog([item])
    
    if item["Item_Color"] == "":
        item["Item_Color"] = get_choice("\n"+" "*MENU_INDENT_A+"Choose the item's color:\n", COLORS)
    else:
        print(("Item Color: " + item["Item_Color"] + " is mandatory for this item").center(APP_WIDTH))
    
    if item["Item_Pattern"] == "":
        item["Item_Pattern"] = get_choice("\n"+" "*MENU_INDENT_A+"Choose the item's pattern:\n", PATTERNS)
    else:
        print(("Item Pattern: " + item["Item_Pattern"] + " is mandatory for this item").center(APP_WIDTH))
    
    while True:
        item["Item_Brand"] = input("\n"+" "*30+"Enter the item's brand (<= 16 characters): ").strip().title()

        if item["Item_Brand"] == "":
            print(("Item Brand is required").center(APP_WIDTH))

        elif len(item["Item_Brand"]) > 16:
            print(("Item Brand must not be longer than 16 characters").center(APP_WIDTH))

        else:
            break
        
    
    return item


#FUNCTION - CATALOG ITEMS
def check_in(base):
    """Show the capsule, fill in every item, and save the catalog."""
    capsule = load_csv(base+"_capsule.csv")
    
    print("\n")
    print(("XX"+"_"*30+"CAPSULE CHECK-IN"+"_"*30+"XX").center(APP_WIDTH))
        
    print("\n")
    show_catalog(capsule)
    
    print("\n")
    print(("XX"+"_"*MENU_INDENT_A+"CATALOG INSTRUCTIONS"+"_"*MENU_INDENT_A+"XX").center(APP_WIDTH))
    print("\n")
    print(("Above is the capsule you will fill for this wardrobe.").center(APP_WIDTH))
    print("\n"+("All items are mandatory, and prefilled values are mandatory attributes.").center(APP_WIDTH))
    print("\n"+("Review this chart, gather all of the items, and return when you "
                "are ready to catalog.").center(APP_WIDTH))
    
    while True:
        check_ready = get_yes_no("\n\n"+("Do you have every item in the capsule?".center(APP_WIDTH)))
        if check_ready:
            break
        else:
            print("\n"+("Gather all of the items and return when you are ready to catalog.").center(APP_WIDTH))
    
    for number, item in enumerate(capsule, start=1):
        print("\n")
        print((">>> Item "+str(number)+" of "+str(len(capsule))+" <<<").center(APP_WIDTH))
        print("\n")
        ask_item_details(item)
        

    write_csv(base+"_catalog.csv", capsule, list(capsule[0].keys()), "w")

    print("\n")
    print(("Wardrobe catalog successfully saved.").center(APP_WIDTH))

    return capsule

    
#FUNCTION - OUTFIT LOG ENTRY
def enter_outfit(base, catalog):
    """Enter an outfit log entry."""    
    outfit_log = load_csv(base+"_outfit_log.csv")                                                           #calling something that exists
    
    outfit = {"outfit_no": len(outfit_log) + 1,
              "Top": "",
              "Top2": "",
              "Bottom": "",
              "Belt": "",
              "Socks": "",
              "Shoes": "",
              "Accessory": ""}
     
    print("\n")
    print(("XX"+"_"*MENU_INDENT_A+" OUTFIT LOG INSTRUCTIONS"+"_"*MENU_INDENT_A+"XX").center(APP_WIDTH))
    print("\n")
    print(("In order to learn how you dress, I need DATA.").center(APP_WIDTH))
    print(("The outfit log tracks items by their Item_IDs.").center(APP_WIDTH))
    
    
    for outfit_comp in ["Top","Top2","Bottom","Belt","Socks","Shoes","Accessory"]:
    
        while True:
            worn_item = input("\n"+" "*MENU_INDENT_B+"Please enter the Item_ID for "+outfit_comp+": ").strip().lower()
            
            if worn_item == "":
                if outfit_comp in ["Top","Bottom","Belt","Socks","Shoes"]:
                    print("This item is required.")
                    continue
                                     
                else:
                    break
                                                            
            for piece in catalog:                                            
                if piece["Item_ID"] == worn_item:
                    
                    if outfit_comp == "Top2":
                        if (piece["Item_Category"] == "Top" and
                            piece["Item_Type"] in LAYER_TOPS and
                            worn_item != outfit["Top"]):
                            outfit[outfit_comp] = worn_item
                            break                                                                      
                
                    elif piece["Item_Category"] == outfit_comp:
                        outfit[outfit_comp] = worn_item
                        break
            
            else:
                print(("You must enter a valid Item_ID for "+outfit_comp+".").center(APP_WIDTH))
                continue
            
            break
            
            
    outfit_log.append(outfit)
    
    write_csv(base+"_outfit_log.csv", outfit_log, list(outfit.keys()), "w")
    
    return outfit_log
    

#FUNCTION - SHOW OUTFIT LOG
def show_outfit_log(outfit_log):
    """Display outfit log."""
    outfit_comp = ["outfit_no","Top","Top2","Bottom","Belt","Socks","Shoes","Accessory"]
    rows = []
    
    for outfit in outfit_log:
        row = []
        for component in outfit_comp:
            value = outfit.get(component, "")
            if value == "":
                value = ("---")
        
            row.append(value)
        rows.append(row)
    
    print_table(outfit_comp, rows)


#FUNCTION - COUNT WEARS
def count_wears(outfit_log):
    """Counts item frequency in outfit log."""
    wears = {}

    for outfit in outfit_log:
        for outfit_comp, item_id in outfit.items():
            if outfit_comp != "outfit_no" and item_id != "":
                wears[item_id] = wears.get(item_id, 0) + 1
    
    return wears

#FUNCTION - NO AND SLOW MOVERS
def no_slow_move(catalog, wears):
    """Identifies the 3 least-worn, and the unworn items."""
    unworn = []
    worn = {}
    
    for piece in catalog:
        item_id = piece["Item_ID"]
        
        if item_id not in wears:
            unworn.append(piece)
        else:
            worn[item_id] = wears[item_id]
    
    least_worn = sorted(worn, key=worn.get)[:3]
    
    print("\n"+("Here are your three least-worn items").center(APP_WIDTH)+"\n")
    
    rows = []
    for item_id in least_worn:
        piece = find_piece(catalog, item_id)
        row = []
        
        for column in COLUMNS:
            row.append(piece[column])
        
        row.append(wears[item_id])
        rows.append(row)
            
    print_table(COLUMNS+["wears"], rows)
    
    print("\n"+("Try incorporating these in more outfits!").center(APP_WIDTH)+"\n")

    print("\n"+("Here are the items you have never worn.").center(APP_WIDTH)+"\n")
    
    if unworn:
        show_catalog(unworn)
        print(("Consider giving them a chance or replace them.").center(APP_WIDTH)+"\n")
    else:
        print(("Great optimizing, you've worn every item at least once!").center(APP_WIDTH)+"\n")
        
#FUNCTION - ITEM MATCHING
def item_match(piece_a, piece_b):
    """Checks catalog pieces against pairing rules."""

    color_a = piece_a["Item_Color"]
    color_b = piece_b["Item_Color"]
    type_a = piece_a["Item_Type"]
    type_b = piece_b["Item_Type"]

                                        
    if (type_a, type_b) in CLASHING_ITEMS or (type_b, type_a) in CLASHING_ITEMS:                                  #Rule: item with item
        return False

    if ((piece_a["Item_Category"] == "Belt" and piece_b["Item_Category"] == "Shoes") or                           #Rule: belt must equal shoe color
       (piece_a["Item_Category"] == "Shoes" and piece_b["Item_Category"] == "Belt")):
        return color_a == color_b

    if (color_a, color_b) in CLASHING_COLORS or (color_b, color_a) in CLASHING_COLORS:                            #Rule: color exceptions
        return False

    if color_a in NEUTRALS or color_b in NEUTRALS:                                                                #Rule: color with color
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
    """Return a category's Item_IDs, rannked by most worn."""                                  
    scores = {}
    
    for piece in catalog:
        item_id = piece["Item_ID"]
        
        if piece["Item_Category"] == category:
            scores[item_id] = wears.get(item_id, 0)
    
    return sorted(scores, key=scores.get, reverse=True)


#FUNCTION - MATCHING PIECE
def match_gate(candidate, chosen):
    """Return catalog piece associated with Item_ID"""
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

#FUNCTION - GENERATE GO-TO OUTFITS
def generate_goto(base, catalog, wears):
    """Solicits desired outfit quantity, generates and displays outfits."""
    outfit_qty = get_choice("\n"+" "*MENU_INDENT_B+"How many outfits would you like to generate?: "+"\n",["1","3","5"], MENU_INDENT_C)
    number = int(outfit_qty)
    outfits = []
    tops = []
    goto_log = load_csv(base+"_goto.csv")
    goto_feedback = load_csv(base+"_goto_feedback.csv")
    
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
            
    if len(outfits) < number:        
        print("Insufficient compatible items to generate all requested outfits.")
    
    
    for goto_no, outfit in enumerate(outfits, start=1):
        
        print((">>- Go-To Outfit #"+str(goto_no)+" -<<").center(APP_WIDTH)+"\n")
        
        rows = []
        
        for component, item_id in outfit.items():
            if item_id == "":
                continue
            
            piece = find_piece(catalog, item_id)
            
            rows.append([component,
                         piece["Item_Type"],
                         piece["Item_Color"],
                         piece["Item_Pattern"],
                         piece["Item_Brand"]])
            
        print_table(["Component","Item Type","Item Color","Item Pattern","Item Brand"], rows)
        
        approval = get_yes_no(("Do you approve of this outfit?: ").center(APP_WIDTH))
        
        comment = ""
        
        if not approval:
            comment = input("Please share feedback about this outfit (or press -Enter-): ")
            
        outfit["goto_no"] = len(goto_log) + 1
        
        if approval:
            approved = "Yes"
        else:
            approved = "No"
            
        feedback = {"goto_no": outfit["goto_no"],
                    "Approved": approved,
                    "Comment": comment}
        
        goto_log.append(outfit)
        goto_feedback.append(feedback)
    
    write_csv(base+"_goto.csv", goto_log, GOTO_COLUMNS, "w")
    write_csv(base+"_goto_feedback.csv", goto_feedback, FEEDBACK_COLUMNS, "w")
    
    return goto_log, goto_feedback
    

#FUNCTION - RUN APPLICATION                                                                                        #A to Z flow chart of the app
def main():
    """Run the WardRobo program."""
    welcome()
    
    press_enter("begin...")
    
    intro_roles()
    
    press_enter("become the Wardrobe Builder...")
    
    intro_builder()
    
    press_enter("view the capsules...")
    
    base = choose_capsule()
    catalog = load_csv(base+"_catalog.csv")

    if not catalog:
        catalog = check_in(base)

    if catalog is None:
        return
    
    show_catalog(catalog)
    
    wrap_builder()
    
    press_enter("become the Wardrobe Analyst...")
    
    intro_analyst()
    
    press_enter("make your first outfit log entry...\n")
    
    show_catalog(catalog)
    
    for entry in range(5):
        enter_outfit(base, catalog)
    
    while True:
        choice = get_choice("\n"+" "*MENU_INDENT_B+"What would you like to do next?"+"\n",
                        ["Make another outfit entry", "Continue to analysis"])
        if choice == "Make another outfit entry":
            enter_outfit(base, catalog)
        else:
            break
    
    outfit_log = load_csv(base + "_outfit_log.csv")
    
    show_outfit_log(outfit_log)
    
    wrap_analyst()
    
    press_enter("become the Wardrobe Stylist. . .")
    
    intro_stylist()
    
    wears = count_wears(outfit_log)
    
    no_slow_move(catalog, wears)
    
    press_enter("generate your Go-To outfit(s). . !")
    
    generate_goto(base, catalog, wears)
    
    wrap_app()

    
###########################################################################################################################################################################

#LIGHTS CAMERA ACTION:



if __name__ == "__main__":                                                                                         #run main() if directly, not if imported (Python code)
    main()                                                                                     