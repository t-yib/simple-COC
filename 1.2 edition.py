import random
import time
import os
import json

SAVE_FILE = "clash_save.json"
os.system('cls' if os.name == 'nt' else 'clear')

# ===== بيانات اللعبة =====
BUILDING_DATA = {
    "Gold Mine": {"base_cost": 1000, "base_prod": 10},
    "Elixir Collector": {"base_cost": 1000, "base_prod": 10},
    "Dark Elixir Collector": {"base_cost": 100000, "base_prod": 10,"unlock":7},
    "Cannon": {"base_cost": 150, "base_dmg": 25},
    "Archer Tower": {"base_cost": 300, "base_dmg": 45},
    "Wizard Tower": {"base_cost": 500, "base_dmg": 70, "unlock": 5},
    "Mortar": {"base_cost": 1000, "base_dmg": 30, "unlock": 6},
    "Wall": {"base_cost": 50, "hp": 100},
    "Gold Storeg" : {"base_cost": 1000, "base_prod": 10,"storeg": 1000,"unlock":1},
    "Elixir Storeg" : {"base_cost": 1000, "base_prod": 10,"storeg": 1000,"unlock":1},
    "Dark Elixir Storeg" : {"base_cost": 100000, "base_prod": 10,"storeg": 1000,"unlock":7},
}

TROOP_DATA = {
    "Barbarian": {"cost": 50, "dmg": 8, "hp": 45, "unlock": 1},
    "Archer": {"cost": 75, "dmg": 11, "hp": 35, "unlock": 2},
    "Goblin": {"cost": 100, "dmg": 25, "hp": 10, "unlock": 3},
    "Giant": {"cost": 200, "dmg": 20, "hp": 300, "unlock": 3},
    "wall breaker": {"cost": 25, "dmg": 20, "hp": 5, "unlock": 3},
    "Ballon": {"cost": 350, "dmg": 40, "hp": 450, "unlock": 4},
    "Wizard": {"cost": 425, "dmg": 60, "hp": 80, "unlock": 5},
    "Hiller": {"cost": 425, "dmg": 0, "hp": 800, "unlock": 6},
    "Hog rider": {"cost": 500, "dmg": 75, "hp": 150, "unlock": 7},
    "Dragon": {"cost": 1000, "dmg": 100, "hp": 900, "unlock": 7},
    "Pekka": {"cost": 2000, "dmg": 250, "hp": 1200, "unlock": 8},
    "Gollome": {"cost": 1750, "dmg": 25, "hp": 2500, "unlock": 9},
    "Magma": {"cost": 2000, "dmg": 25, "hp": 4000, "unlock": 10},
    "E-Dragon": {"cost": 3000, "dmg": 450, "hp": 1750, "unlock": 11},
    "Snow-Gollome": {"cost": 2500, "dmg": 50, "hp": 1500, "unlock": 11},
    "Yeti": {"cost": 3500, "dmg": 550, "hp": 2000, "unlock": 12},
    "goku": {"cost": 1, "dmg": 30000, "hp": 50000, "unlock": -1},
}

HERO_DATA = {
    "Barbarian King": {"cost": 15000, "dmg": 1000, "hp": 15000, "unlock": 7, "lvl": 1},
    "Archer Queen": {"cost": 35000, "dmg": 1500, "hp": 10000, "unlock": 8,  "lvl": 1},
    "Steve": {"cost": -1, "dmg": 1500000, "hp": 100000, "unlock": 19, "lvl": 1},
}

CAMPAIGN = [
    {"name": "Goblin Village", "defense": 30, "loot": 750},
    {"name": "Orc Camp", "defense": 150, "loot": 1250},
    {"name": "Dark Castle", "defense": 750, "loot": 2500},
    {"name": "Dragon Lair", "defense": 4000, "loot": 5000},
    {"name": "Pekka mome", "defense":22500, "loot": 10000},
]

village = {
    "name": "Village",
    "gold": 250,
    "elixir": 250,
    "d-elixir":0,
    "g-storeg": 1000,
    "e-storeg": 1000,
    "d-e-storeg": 100,
    "town_hall": 1,
    "buildings": {},
    "walls": 10,
    "troops": {t:0 for t in TROOP_DATA},
    "heroes": {h:0 for h in HERO_DATA},
    "shields": 0,
    "trophies":0,
    "clan": None,
    "campaign_progress": 0,
}

def clear(): os.system('cls' if os.name == 'nt' else 'clear')

def save_game():
    with open(SAVE_FILE, 'w') as f: json.dump(village, f)
    print("Game Saved!")

def load_game():
    global village
    try:
        with open(SAVE_FILE, 'r') as f: village = json.load(f)
        print("Game Loaded!")
    except:
        init_village()
    time.sleep(1)

def init_village():
    village["buildings"] = {
        "Gold Mine": {"lvl": 1, "count": 1},
        "Elixir Collector": {"lvl": 1, "count": 1},
        "Dark Elixir Collector": {"lvl": 1, "count": 1},
        "Elixir Storeg": {"lvl": 1, "count": 2},
        "Gold Storeg": {"lvl": 1, "count": 2},
        "Dark Elixir Storeg": {"lvl":1,"count":0},
        "Cannon": {"lvl": 1, "count": 1},
        "Archer Tower": {"lvl": 1, "count": 0},
        "Wizard Tower": {"lvl": 1, "count": 0},
        "Mortar": {"lvl": 1, "count": 0},
    }

def get_building_stat(name):
    lvl = village["buildings"][name]["lvl"]
    data = BUILDING_DATA[name]
    if "prod" in data: return data["base_prod"] * lvl
    if "dmg" in data: return data["base_dmg"] * lvl
    return 0

def show_village():
    clear()
    print(f"===== {village['name']} - Town Hall Lv.{village['town_hall']} =====")
    if village["town_hall"] < 7:
        print(f"🏆 {village['trophies']} | 🛡️ {int(village['shields'])}h | 👑 Clan: {village['clan'] or 'None'}")
        print(f"💰 {village['gold']}/{BUILDING_DATA['Gold Storeg']['storeg'] * village['buildings']['Gold Storeg']['lvl'] * village['buildings']['Gold Storeg']['count'] } | 🧪 {village['elixir']}/{BUILDING_DATA['Elixir Storeg']['storeg'] * village['buildings']['Elixir Storeg']['lvl'] * village['buildings']['Elixir Storeg']['count']} \n")
    elif village["town_hall"] >= 7:
        print(f"🏆 {village['trophies']} | 🛡️ {int(village['shields'])}h | 👑 Clan: {village['clan'] or 'None'}")
        print(f"💰 {village['gold']}/{BUILDING_DATA['Gold Storeg']['storeg'] * village['buildings']['Gold Storeg']['lvl'] * village['buildings']['Gold Storeg']['count'] } | 🧪 {village['elixir']}/{BUILDING_DATA['Elixir Storeg']['storeg'] * village['buildings']['Elixir Storeg']['lvl'] * village['buildings']['Elixir Storeg']['count']} / 🕸️{BUILDING_DATA['Elixir Storeg']['storeg'] * village['buildings']['Elixir Storeg']['lvl'] * village['buildings']['Elixir Storeg']['count']}\n")

    print("-----{BUILDINGS}-----")
    for name, data in village["buildings"].items():
        if data["count"] > 0:
            stat = get_building_stat(name)
            stat_name = "Prod" if "prod" in BUILDING_DATA[name] else "DMG"
            print(f"{name} x{data['count']} [Lv.{data['lvl']}] {stat_name}:{stat}")

    print(f"Walls: {village['walls']} [100 HP each]")
    print("\n-------{ARMY}--------")
    for name, count in village["troops"].items():
        if count > 0: print(f"{name}: {count}")
    
    
    print("\n-------{Heros}--------")
    for name, count  in village["heroes"].items():
        if count > 0: print(f"HERO {name}: Lv.{lvl}")
    print("")
    print("="*45)
    
    
def collect_resources():
    gold = 10 * village["buildings"]["Gold Mine"]["count"] *  village["buildings"]["Gold Mine"]["lvl"]  ; elixir = 10 * village["buildings"]["Elixir Collector"]["count"] *  village["buildings"]["Elixir Collector"]["lvl"]
    gold += get_building_stat("Gold Mine") * village["buildings"]["Gold Mine"]["count"]
    elixir += get_building_stat("Elixir Collector") * village["buildings"]["Elixir Collector"]["count"]
    village["gold"] += gold; village["elixir"] += elixir
    print(f"Collected! +{gold} Gold | +{elixir} Elixir"); time.sleep(2)
    a = BUILDING_DATA['Elixir Storeg']['storeg'] * village['buildings']['Elixir Storeg']['lvl'] * village['buildings']['Elixir Storeg']['count']
    if  a < village["elixir"]:
        village["elixir"] = BUILDING_DATA['Elixir Storeg']['storeg'] * village['buildings']['Elixir Storeg']['lvl'] * village['buildings']['Elixir Storeg']['count']
        print("elixir storeg full!")
    if  BUILDING_DATA['Gold Storeg']['storeg'] * village['buildings']['Gold Storeg']['lvl'] * village['buildings']['Gold Storeg']['count']< village["gold"]:
        village["gold"] = BUILDING_DATA['Gold Storeg']['storeg'] * village['buildings']['Gold Storeg']['lvl'] * village['buildings']['Gold Storeg']['count']
        print("gold storeg full!")
        time.sleep(1)
        

def upgrade_building():
    show_village()
    name = input("Which building to upgrade? ").title()
    if name not in village["buildings"] or village["buildings"][name]["count"] == 0:
        print("You don't have this building!"); time.sleep(0.5); return

    current_lvl = village["buildings"][name]["lvl"]
    cost = BUILDING_DATA[name]["base_cost"] * current_lvl * 2

    if "unlock" in BUILDING_DATA[name] and village["town_hall"] < BUILDING_DATA[name]["unlock"]:
        print(f"Unlocks at Town Hall Lv.{BUILDING_DATA[name]['unlock']}"); time.sleep(2); return

    if village["gold"] >= cost:
        village["gold"] -= cost
        village["buildings"][name]["lvl"] += 1
        print(f"{name} upgraded to Lv.{village['buildings'][name]['lvl']}!")
    else: print(f"Need {cost} Gold!")
    time.sleep(2)

def build_new():
    show_village()
    print("\n[1] Cannon 150g [2] Archer 300g [3] Wizard 500g [4] Mortar 1000g")
    print("[5] Gold Mine 1000g [6] Elixir 1000g [7] Wall 50g")
    choice = input(">>> ")
    costs = {"1":"Cannon","2":"Archer Tower","3":"Wizard Tower","4":"Mortar","5":"Gold Mine","6":"Elixir Collector","7":"Wall","8":"Dark Elixir Storeg"}
    if choice in costs:
        name = costs[choice]
        cost = BUILDING_DATA[name]["base_cost"]
        if "unlock" in BUILDING_DATA[name] and village["town_hall"] < BUILDING_DATA[name]["unlock"]:
            print("TH too low!"); time.sleep(1); return
        if village["gold"] >= cost:
            village["gold"] -= cost
            if name == "Wall": village["walls"] += 1
            else: village["buildings"][name]["count"] += 1
            print(f"Built {name}!")
        else: print("Not enough Gold!")
    time.sleep(1)

def train_troops():
    show_village()
    print("\nTRAIN TROOPS:")
    i=1
    for name, data in TROOP_DATA.items():
        if village["town_hall"] >= data["unlock"] >= 0:
            print(f"[{i}] {name} - {data['cost']} Elixir")
            i+=1
    choice = input(">>> "); amount = int(input("How many? "))
    names = list([n for n,d in TROOP_DATA.items() if village["town_hall"] >= d["unlock"]])
    if int(choice)-1 < len(names):
        name = names[int(choice)-1]
        cost = TROOP_DATA[name]["cost"] * amount
        if village["elixir"] >= cost:
            village["elixir"] -= cost
            village["troops"][name] += amount
            print(f"Trained {amount} {name}!")
        else: print("Not enough Elixir!")
    time.sleep(1)

def upgrade_town_hall():
    cost = int(village["town_hall"] *village["town_hall"] * 2000 + 2000 )
    if village["town_hall"] < 18:
        if village["gold"] >= cost and village["elixir"] >= cost:
            village["gold"] -= cost; village["elixir"] -= cost
            village["town_hall"] += 1
            print(f"TOWN HALL UPGRADED TO LV.{village['town_hall']}!!!")
        
            for name, data in BUILDING_DATA.items():
                if "unlock" in data and data["unlock"] == village["town_hall"]:
                    print(f"Unlocked: {name}!")
            
        else: print(f"Need {cost} Gold and Elixir")
        time.sleep(2)
    else:
        print("max lvl")
        time.sleep(2)

def attack_player():
    if sum(village["troops"].values()) == 0: print("Train troops!"); time.sleep(1); return
    if village["shields"] > 0: print("You have a shield!"); time.sleep(1); return

    print("Searching..."); time.sleep(random.randint(2, 7))
    enemy = {
        "trophies": random.randint(village["trophies"]-0, village["trophies"]+100),
        "gold": random.randint(500, 2000) * village["town_hall"],
        "elixir": random.randint(500, 2000) * village["town_hall"],
        "defense": village["town_hall"] * 40 + random.randint(10,50)
    }
    print(f"Found TH{village['town_hall']} Village | Trophies: {enemy['trophies']}")
    print(f"Loot: {enemy['gold']}g | {enemy['elixir']}e")
    input("Attack? [Enter]")

    army_power = sum(village["troops"][t] * TROOP_DATA[t]["dmg"] for t in village["troops"])
    hero_power = sum(village["heroes"][h] * HERO_DATA[h]["dmg"] for h in village["heroes"])
    total_power = army_power + hero_power

    if total_power > enemy["defense"]:
        loot_g = int(enemy["gold"] * 1)
        loot_e = int(enemy["elixir"] * 1)
        
        village["gold"] += loot_g
        village["elixir"] += loot_e 
        tr = int(random.randint(15, 48))
        village["trophies"] += tr
        print("You Win! ⭐⭐⭐")
        print(f"3 STARS VICTORY! +{loot_g}💰 +{loot_e}🧪 +{tr}🏆")
        for t in village["troops"]: village["troops"][t] = int(village["troops"][t] * 0.8) # 70% ماتوا
        time.sleep(3)
        
        a = BUILDING_DATA['Elixir Storeg']['storeg'] * village['buildings']['Elixir Storeg']['lvl'] * village['buildings']['Elixir Storeg']['count']
        if  a < village["elixir"]:
            village["elixir"] = BUILDING_DATA['Elixir Storeg']['storeg'] * village['buildings']['Elixir Storeg']['lvl'] * village['buildings']['Elixir Storeg']['count']
            print("elixir storeg full!")
        if  BUILDING_DATA['Gold Storeg']['storeg'] * village['buildings']['Gold Storeg']['lvl'] * village['buildings']['Gold Storeg']['count']< village["gold"]:
            village["gold"] = BUILDING_DATA['Gold Storeg']['storeg'] * village['buildings']['Gold Storeg']['lvl'] * village['buildings']['Gold Storeg']['count']
            print("gold storeg full!")
            time.sleep(1)
    else:
        if village["trophies"] == 0:
            print("DEFEAT!")
            for t in village["troops"]: village["troops"][t] = int(village["troops"][t] * 0.5)
        else:
            loot_t = random.randint(5, 20)
            village["trophies"] -= loot_t
            print(f"DEFEAT! -{loot_t}🏆")
            village["troops"] = {t:0 for t in village["troops"]}
            for t in village["troops"]: village["troops"][t] = int(village["troops"][t] * 0.3)

    village["shields"] = 24 
    time.sleep(2)
    kr = random.randint(1,1)
    if kr == 1:
        vilage_was_attacked()

def campaign_mode():
    show_village()
    print("\n--- CAMPAIGN ---")
    for i, m in enumerate(CAMPAIGN):
        status = "✓" if i < village["campaign_progress"] else "🔒" if i > village["campaign_progress"] else ">"
        print(f"[{i+1}] {status} {m['name']} - Defense: {m['defense']}")

    choice = int(input("Choose mission: ")) - 1
    if choice > village["campaign_progress"]: print("Locked!"); time.sleep(1); return

    mission = CAMPAIGN[choice]
    heros_power =sum(village["heroes"][h] * HERO_DATA[h]["dmg"] for h in village["heroes"])
    army_power = sum(village["troops"][t] * TROOP_DATA[t]["dmg"] for t in village["troops"])

    if army_power + heros_power > mission["defense"]:
        village["gold"] += mission["loot"]; village["elixir"] += mission["loot"];
        village["campaign_progress"] = max(village["campaign_progress"], choice+1)
        print(f"MISSION COMPLETE! +{mission['loot']} Gold & Elixir")
        a = BUILDING_DATA['Elixir Storeg']['storeg'] * village['buildings']['Elixir Storeg']['lvl'] * village['buildings']['Elixir Storeg']['count']
        
        if  a < village["elixir"]:
            village["elixir"] = BUILDING_DATA['Elixir Storeg']['storeg'] * village['buildings']['Elixir Storeg']['lvl'] * village['buildings']['Elixir Storeg']['count']
            print("elixir storeg full!")
        if  BUILDING_DATA['Gold Storeg']['storeg'] * village['buildings']['Gold Storeg']['lvl'] * village['buildings']['Gold Storeg']['count']< village["gold"]:
            village["gold"] = BUILDING_DATA['Gold Storeg']['storeg'] * village['buildings']['Gold Storeg']['lvl'] * village['buildings']['Gold Storeg']['count']
            print("gold storeg full!")
            time.sleep(1)
    else: print("MISSION FAILED!")
    time.sleep(2)

def clan_menu():
    b = 250 *village["town_hall"]
    print("\n--- CLAN ---")
    print("[1] Create Clan - 5000💰")
    print("[2] Join Random Clan")
    print("[3] Clan War")
    choice = input(">>> ")
    if choice == "1" and village["gold"] >= 5000:
        n = input("clan name is: ")
        village["gold"] -= 5000
        village["clan"] = n
        print("-5000💰")
        print(f"Clan {village['clan']} Created!")
        time.sleep(1)
    elif choice == "2":
        village["clan"] = random.choice(["C.O.C friends","ملوك كلاش","اساطير كلاش","Dz kings","28Os","bok_bok","الجزائر","s64"])
        print(f"Joined {village['clan']}!")
        time.sleep(2)
    elif choice == "3" and village["clan"]:
        print("CLAN WAR STARTED!");  time.sleep(3)
        print("war day...")
        time.sleep(2)
      
        win = random.random() < 0.5
        if win :
             print("WAR WON!")
             time.sleep(1)
             print(f"your clan:({random.randint (30, 50)})⭐({random.randint(5, 29)}):enemy clan")
             time.sleep(2)
        else:
            print("War Lost!")
            time.sleep(1)
            print(f"your clan:({random.randint (5, 29)})⭐({random.randint(30, 50)}):enemy clan")
            time.sleep(2)
            
        if win: village["gold"] +=b ;print(f"+{b}💰");time.sleep(3)
    
def main_menu():
    while True:
        show_village()
        print("\n[1] Collect [2] Build/Upgrade [3] Train [4] Attack [5] camp")
        print("[6] Town Hall [7] Clan [8]heros")
        print("")
        print("[s] Save")
        print("[e] Exit")
        print("[f] Save And Exit")
        choice = input(">>> ")

        if choice == "1": collect_resources()
        elif choice == "2":
            print("[1] Upgrade [2] Build New"); sub = input(">>> ")
            if sub == "1": upgrade_building()
            else: build_new()
        elif choice == "3": train_troops()
        elif choice == "4": attack_player()
        elif choice == "5": campaign_mode()
        elif choice == "6": upgrade_town_hall()
        elif choice == "7": clan_menu()
        elif choice == "s": save_game()
        elif choice == "8": 
            if village["town_hall"] >= 7:
                heros_menu()
            else:
                print("shuld town-hall be lvl 7")
                time.sleep(1)
        elif choice == "cheat": cheat_menu()
        elif choice == "e": break
        elif choice == "f": save_game();     break

        if village["shields"] > 0: village["shields"] -= 0.5
        
def upgrade_heros():
    print("pick a hero:")
    print("[1]Barbarian King | [2]Archer quean | [3]back")
    z = int(input(">>>"))
    if z == 1:   
        if  not village["heroes"]["Barbarian King"] == 1:
            print("you should unlock this hero first")
        else:
            cost = HERO_DATA["Barbarian King"]["lvl"] * 50000 * 1.5
            print(f"cost is {cost}")
            print("[1]upgrade [2]back")
            p = input(">>>")
            if p == "2": upgrade_heros()
            elif p == "1":print("")
        
    
    
    elif z == 3:print("back"); time.sleep(1)
def heros_menu():
    print("wellcome to heros menu")
    print("what you want to do:")
    print("[1]buy a hero | [2]upgrade a hero")
    w = int(input(">>>"))
    if w == 1:
        print("pick a hero:")
        print("[1]Barbarian King | [2]Archer quean")
        x = int(input(">>>"))
        if x == 1:
            if village["heroes"]["Barbarian King"] == 1:
                print("you have this hero alredy")
                time.sleep(2)
            else:
                if village["town_hall"] >= HERO_DATA["Barbarian King"]["unlock"]:
                        if  HERO_DATA["Barbarian King"]["unlock"] <= village["town_hall"]:
                            if HERO_DATA["Barbarian King"]["cost"] <= village["elixir"]:
                                village["heroes"]["Barbarian King"] = 1
                                village["elixir"] -=HERO_DATA["Barbarian King"]["cost"]
                                print(f"-{HERO_DATA['Barbarian King']['cost']}")
                                print(f"Unlocked:Barbarian King!")
                                time.sleep(2)
                            else:
                                print(f"Need {HERO_DATA['Barbarian King']['cost']} Elixir")
                                time.sleep(2)
                else:
                    print(f"you shuld be town hall lvl: {HERO_DATA['Barbarian King']['unlock']}")
                    time.sleep(2)
        elif x == 2:
            if village["heroes"]["Archer Queen"] == 1:
                print("you have this hero alredy")
                time.sleep(2)
            else:
            
        
                if village["town_hall"] >= HERO_DATA["Archer Queen"]["unlock"]:
                    if  HERO_DATA["Archer Queen"]["unlock"] <= village["town_hall"]:
                        if HERO_DATA["Archer Queen"]["cost"] <= village["elixir"]:
                                village["heroes"]["Archer Queen"] = 1
                                village["elixir"] -=HERO_DATA["Archer Queen"]["cost"]
                                print(f"-{HERO_DATA['Archer Queen']['cost']}")
                                print(f"Unlocked:Archer Queen!")
                                time.sleep(2)
                        else:
                                print(f"Need {HERO_DATA['Archer Queen']['cost']} Elixir")
                                time.sleep(2)
                else:
                        print(f"you shuld be town hall lvl: {HERO_DATA['Archer Queen']['unlock']}")
                        time.sleep(2)
    
        else:
            print("pick an inviable numbre")
    elif w == 2 : upgrade_heros()
    else:
        print("your choice is invailed")
def cheat_menu():
    print("[1]fill storeg [2]mega storeg [3]town hall 9999 [4]+9999🏆[5]break shield [6]steve the hero ")
    c = input(">>>")
    if c == "1":
        village["gold"] += 9999999999 * 999999999999
        village["elixir"] += 9999999999 * 999999999999
        print("storeg filled!")
        if  BUILDING_DATA['Elixir Storeg']['storeg'] * village['buildings']['Elixir Storeg']['lvl'] * village['buildings']['Elixir Storeg']['count'] < village["elixir"] :
            village["elixir"] = BUILDING_DATA['Elixir Storeg']['storeg'] * village['buildings']['Elixir Storeg']['lvl'] * village['buildings']['Elixir Storeg']['count']
        if  BUILDING_DATA['Gold Storeg']['storeg'] * village['buildings']['Gold Storeg']['lvl'] * village['buildings']['Gold Storeg']['count']< village["gold"]:
            village["gold"] = BUILDING_DATA['Gold Storeg']['storeg'] * village['buildings']['Gold Storeg']['lvl'] * village['buildings']['Gold Storeg']['count']
        time.sleep(1)
        CS()
    elif c == "2":
        BUILDING_DATA['Elixir Storeg']['storeg'] = 999999999999999999
        BUILDING_DATA['Gold Storeg']['storeg'] = 999999999999999999
        print("mega storeg on!")
        time.sleep(1)
    elif c == "3":
        village["town_hall"] = 18
        print("townhall upgraded to lvl 18!")
        time.sleep(1)
    elif c == "4":
        village["trophies"] += 9999
        print("+9999🏆")
        time.sleep(1)
    elif c == "5":
        village["shields"] = 0
        print("shield breaked!")
        time.sleep(1)
    elif c == "6":
        village["heroes"]["Steve"] = 1
        print(f"Unlocked:Steve!")
        time.sleep(2)
        
        
    elif c == "bok bok":
        BUILDING_DATA['Elixir Storeg']['storeg'] = 999999999999999999
        BUILDING_DATA['Gold Storeg']['storeg'] = 999999999999999999
        print("mega storeg on!")
        village["gold"] += 9999999999 * 999999999999
        village["elixir"] += 9999999999 * 999999999999
        print("storeg filled!")
        CS()
        
        
        village["town_hall"] = 18
        print("townhall upgraded to lvl 18!")
        village["trophies"] += 9999
        print("+9999🏆")
        village["shields"] = 0
        print("shield breaked!")
        village["troops"]["goku"] = 10
        time.sleep(1)
    CS()
name_lclc=["zamba9i9","suiiii","yahiadz","7anklis","zoro","gogo ga ga","fih...","tralalilo tralala","svdx","bruh","banana joe"]  
def vilage_was_attacked():
    o = random.randint(1,11)
    ts = random.randint(village["trophies"]-0, village["trophies"]+100)
    print(f"your village was attaked by:{name_lclc[o]}")
    print(f"trophies:{ts}")
    time.sleep(2)
    l = random.randint(1,6)
    if l == 1:
        tso = random.randint(3,15)
        e = int(village["elixir"] / 15)
        el =int(e * village["town_hall"])
        village["elixir"] -= el
        g = int(village["gold"] / 12)
        gl =int(g * village["town_hall"])
        village["gold"] -= gl
        village["trophies"] += tso
        o2 = random.randint(0,25)
        print("you win")
        print(f"he broke {o2}% of your village")
        print(f"-{el}🧪")
        print(f"-{gl}💰")
        print(f"+{tso}🏆")
        time.sleep(2)
        CS()
    elif l == 2:
        tso = random.randint(3,15)
        e = int(village["elixir"] / 12)
        el =int(e * village["town_hall"])
        village["elixir"] -= el
        g = int(village["gold"] / 10)
        gl =int(g * village["town_hall"])
        village["gold"] -= gl
        village["trophies"] -= tso
        o2 = random.randint(25,50)
        print("you lost")
        print(f"he broke {o2}% of your village")
        print(f"-{el}🧪")
        print(f"-{gl}💰")
        print(f"-{tso}🏆")
        time.sleep(2)
        CS()
    elif l == 3:
        tso = random.randint(15,20)
        e = int(village["elixir"] / 10)
        el =int(e * village["town_hall"])
        village["elixir"] -= el
        g = int(village["gold"] / 8)
        gl =int(g * village["town_hall"])
        village["gold"] -= gl
        village["trophies"] -= tso
        o2 = random.randint(50,75)
        print("you lost")
        print(f"he broke {o2}% of your village")
        print(f"-{el}🧪")
        print(f"-{gl}💰")
        print(f"-{tso}🏆")
        time.sleep(2)
        CS()
    elif l == 4:
        tso = random.randint(20,25)
        e = int(village["elixir"] / 8)
        el =int(e * village["town_hall"])
        village["elixir"] -= el
        g = int(village["gold"] / 6)
        gl =int(g * village["town_hall"])
        village["gold"] -= gl
        village["trophies"] -= tso
        o2 = random.randint(75,99)
        print("you lost")
        print(f"he broke {o2}% of your village")
        print(f"-{el}🧪")
        print(f"-{gl}💰")
        print(f"-{tso}🏆")
        time.sleep(2)
        CS()
    elif l == 5:
        tso = random.randint(25,30)
        e = int(village["elixir"] / 8)
        el =int(e * village["town_hall"])
        village["elixir"] -= el
        g = int(village["gold"] / 6)
        gl =int(g * village["town_hall"])
        village["gold"] -= gl
        village["trophies"] -= tso
        o2 = 100
        print("you lost")
        print(f"he broke {o2}% of your village")
        print(f"-{el}🧪")
        print(f"-{gl}💰")
        print(f"-{tso}🏆")
        time.sleep(2)
        CS()
    elif l == 6:
        tso = random.randint(25,30)
        e = int(village["elixir"] / 17)
        el =int(e * village["town_hall"])
        village["elixir"] -= el
        g = int(village["gold"] / 17)
        gl =int(g * village["town_hall"])
        village["gold"] -= gl
        village["trophies"] += tso
        o2 =0
        print("you win")
        print(f"he broke {o2}% of your village")
        print(f"-{el}🧪")
        print(f"-{gl}💰")
        print(f"+{tso}🏆")
        time.sleep(2)
        CS()
        
def CS():
    if village["trophies"] <= 0:
        village["trophies"] = 0
    if village["gold"] <= 0:
        village["gold"] = 0
    if village["elixir"] <= 0:
        village["elixir"] = 0
    if  BUILDING_DATA['Elixir Storeg']['storeg'] * village['buildings']['Elixir Storeg']['lvl'] * village['buildings']['Elixir Storeg']['count'] < village["elixir"] :
        village["elixir"] = BUILDING_DATA['Elixir Storeg']['storeg'] * village['buildings']['Elixir Storeg']['lvl'] * village['buildings']['Elixir Storeg']['count']
        print("elixir storeg full!")
        time.sleep(1)
    if  BUILDING_DATA['Gold Storeg']['storeg'] * village['buildings']['Gold Storeg']['lvl'] * village['buildings']['Gold Storeg']['count']< village["gold"]:
        village["gold"] = BUILDING_DATA['Gold Storeg']['storeg'] * village['buildings']['Gold Storeg']['lvl'] * village['buildings']['Gold Storeg']['count']
        print("gold stoger full!")
        time.sleep(1)
    
    
    
    

# ============ START ============ #
print("==== CLASH OF CLANS v1.2 ====")
print("[1] New Game [2] Load Game")
opt = input(">>> ")

if opt == "2": load_game()
else:
    village["name"] = input("Village Name: ")
    init_village()

main_menu()
print("Thanks for playing!")
#===============================#