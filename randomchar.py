from pypdf import PdfReader, PdfWriter
import json
import random


occupation = {
    "Blacksmith": {
        "weapon": "Warhammer",
        "trade_goods": ["Iron bars", "Steel blades", "Forged tools"]
    },
    "Farmer": {
        "weapon": "Scythe",
        "trade_goods": ["Grain", "Vegetables", "Wool"]
    },
    "Weaver": {
        "weapon": "Scissors",
        "trade_goods": ["Cloth", "Yarn", "Wool"]
    },
    "Carpenter": {
        "weapon": "Axe",
        "trade_goods": ["Wood", "Furniture", "Tools"]
    },
    "Baker": {
        "weapon": "Knife",
        "trade_goods": ["Bread", "Flour", "Pastries"]
    },
    "Healer": {
        "weapon": "Scalpel",
        "trade_goods": ["Herbs", "Salves", "Potions"]
    },
    "Scribe": {
        "weapon": "Quill",
        "trade_goods": ["Parchment", "Ink", "Books"]
    },
    "Shepherd": {
        "weapon": "Shepherd's Crook",
        "trade_goods": ["Wool", "Cheese", "Milk"]
    },
    "Potter": {
        "weapon": "Chisel",
        "trade_goods": ["Pottery", "Clay", "Glaze"]
    },
    "Miller": {
        "weapon": "Sickle",
        "trade_goods": ["Flour", "Grain", "Beer"]
    },
    "Tailor": {
        "weapon": "Needle",
        "trade_goods": ["Fabric", "Clothing", "Thread"]
    },
    "Hunter": {
        "weapon": "Bow and Arrows",
        "trade_goods": ["Game", "Furs", "Arrows"]
    },
    "Fisherman": {
        "weapon": "Fishing Rod",
        "trade_goods": ["Fish", "Salt", "Nets"]
    },
    "Miner": {
        "weapon": "Pickaxe",
        "trade_goods": ["Ore", "Gems", "Coal"]
    },
    "Cooper": {
        "weapon": "Mallet",
        "trade_goods": ["Barrels", "Casks", "Wood"]
    },
    "Tanner": {
        "weapon": "Knife",
        "trade_goods": ["Leather", "Hides", "Tanning Salts"]
    },
    "Herdsman": {
        "weapon": "Staff",
        "trade_goods": ["Meat", "Hides", "Wool"]
    },
    "Cartographer": {
        "weapon": "Compass",
        "trade_goods": ["Maps", "Parchment", "Ink"]
    },
    "Cartwright": {
        "weapon": "Hammer",
        "trade_goods": ["Wagons", "Wheels", "Wood"]
    },
    "Cobbler": {
        "weapon": "Needle",
        "trade_goods": ["Shoes", "Leather", "Thread"]
    },
    "Glassblower": {
        "weapon": "Blowpipe",
        "trade_goods": ["Glass", "Mirrors", "Glassware"]
    },
    "Tinsmith": {
        "weapon": "Hammer",
        "trade_goods": ["Tinware", "Tools", "Metal"]
    },
    "Herbalist": {
        "weapon": "Mortar and Pestle",
        "trade_goods": ["Herbs", "Poultices", "Tinctures"]
    },
    "Bone-setter": {
        "weapon": "Splint",
        "trade_goods": ["Splints", "Bandages", "Herbs"]
    },
    "Midwife": {
        "weapon": "Needle",
        "trade_goods": ["Herbs", "Bandages", "Baby Clothes"]
    },
    "Squire": {
        "weapon": "Dagger",
        "trade_goods": ["Armor", "Weapons", "Supplies"]
    },
    "Servant": {
        "weapon": "Knife",
        "trade_goods": ["Food", "Cleaning Supplies", "Cloth"]
    },
    "Laborer": {
        "weapon": "Pickaxe",
        "trade_goods": ["Stone", "Wood", "Tools"]
    },
    "Dyer": {
        "weapon": "Brush",
        "trade_goods": ["Dyed Cloth", "Dyes", "Wool"]
    },
    "Fuller": {
        "weapon": "Fuller's Stick",
        "trade_goods": ["Cloth", "Wool", "Dyes"]
    },
    "Leatherworker": {
        "weapon": "Knife",
        "trade_goods": ["Leather Goods", "Belts", "Harnesses"]
    },
    "Furrier": {
        "weapon": "Needle",
        "trade_goods": ["Furs", "Clothing", "Thread"]
    },
    "Bookbinder": {
        "weapon": "Knife",
        "trade_goods": ["Books", "Leather", "Paper"]
    },
    "Glazier": {
        "weapon": "Hammer",
        "trade_goods": ["Glass", "Mirrors", "Tools"]
    },
    "Saddler": {
        "weapon": "Knife",
        "trade_goods": ["Saddles", "Harnesses", "Leather"]
    },
    "Wheelwright": {
        "weapon": "Hammer",
        "trade_goods": ["Wheels", "Axles", "Wood"]
    },
    "Mason": {
        "weapon": "Chisel",
        "trade_goods": ["Stone", "Tools", "Mortar"]
    },
    "Bricklayer": {
        "weapon": "Trowel",
        "trade_goods": ["Bricks", "Mortar", "Tools"]
    },
    "Farrier": {
        "weapon": "Hoof Knife",
        "trade_goods": ["Horseshoes", "Leather", "Tools"]
    },
    "Shipwright": {
        "weapon": "Saw",
        "trade_goods": ["Timber", "Sails", "Tools"]
    },
    "Navigator": {
        "weapon": "Compass",
        "trade_goods": ["Maps", "Charts", "Navigational Tools"]
    },
    "Cook": {
        "weapon": "Knife",
        "trade_goods": ["Food", "Spices", "Ingredients"]
    },
    "Butcher": {
        "weapon": "Cleaver",
        "trade_goods": ["Meat", "Bones", "Offal"]
    },
    "Fishmonger": {
        "weapon": "Net",
        "trade_goods": ["Fish", "Salt", "Spices"]
    },
    "Peddler": {
        "weapon": "Bag",
        "trade_goods": ["Goods", "Trinkets", "Food"]
    },
    "Merchant": {
        "weapon": "Ledger",
        "trade_goods": ["Goods", "Money", "Spices"]
    },
    "Watchman": {
        "weapon": "Torch",
        "trade_goods": ["Torches", "Weapons", "Supplies"]
    },
    "Night Guard": {
        "weapon": "Spear",
        "trade_goods": ["Armor", "Weapons", "Supplies"]
    },
    "Alchemist": {
        "weapon": "Mortar",
        "trade_goods": ["Potions", "Elixirs", "Reagents"]
    }
}

races = {
    "Human": {
        "race": "Human",
        "attribute_modifiers": {
            "Strength": 0,
            "Agility": 0,
            "Vigor": 0,
            "Smarts": 0,
            "Spirit": 0,
            "Pace": 0,
            "Toughness": 0
        },
        "description": "Humans are adaptable and versatile, with no inherent racial bonuses. They can choose any race's traits.",
        "Hindrance": "None",
        "Edges": "None"
    },
    "Elf": {
        "race": "Elf",
        "attribute_modifiers": {
            "Strength": 0,
            "Agility": 4,
            "Smarts": 0,
            "Spirit": 0,
            "Pace": 0,
            "Vigor": 0,
            "Toughness": 0
        },
        "Hindrance": "All Thumbs",
        "Edges": "Low Light Vision",
        "description": "Elves are agile, intelligent, and have a deep connection to nature and magic."
    },
    "Dwarf": {
        "race": "Dwarf",
        "attribute_modifiers": {
            "Strength": 0,
            "Agility": 0,
            "Smarts": 0,
            "Spirit": 0,
            "Vigor": 6,
            "Pace": -1,
            "Toughness": 0
        },
        "Hindrance": "Reduced Pace",
        "Edges": "Low Light Vision",
        "description": "Dwarves are strong, resilient, and skilled in mining, crafting, and combat."
    },
    "Halfling": {
        "race": "Halfling",
        "attribute_modifiers": {
            "Strength": 0,
            "Agility": 0,
            "Vigor": 0,
            "Smarts": 0,
            "Spirit": 6,
            "Pace": -1,
            "Toughness": 0
        },
        "Hindrance": "Reduced Pace",
        "Edges": "Luck",
        "description": "Halflings are quick, clever, and have a knack for survival and luck."
    },
    "Gnome": {
        "race": "Gnome",
        "attribute_modifiers": {
            "Strength": 0,
            "Agility": 0,
            "Vigor": 0,
            "Smarts": 6,
            "Pace": -1,
            "Spirit": 0,
            "Toughness": 0
        },
        "Hindrance": "Reduced Pace",
        "Edges": "Low Light Vision",
        "description": "Gnomes are curious, inventive, and often excel in magic and engineering."
    },
    "Half-Elf": {
        "race": "Half-Elf",
        "attribute_modifiers": {
            "Strength": 0,
            "Agility": 6,
            "Vigor": 0,
            "Smarts": 0,
            "Spirit": 0,
            "Pace": 0,
            "Toughness": 0
        },
        "Hindrance": "Outsider",
        "Edges": "Low Light Vision",
        "description": "Half-Elves are a blend of human and elven traits, with heightened charisma and intelligence."
    },
    "Half-Orc": {
        "race": "Half-Orc",
        "attribute_modifiers": {
            "Strength": 0,
            "Agility": 0,
            "Vigor": 6,
            "Smarts": 0,
            "Spirit": 0,
            "Pace": 0,
            "Toughness": 0
        },
        "Hindrance": "Outsider",
        "Edges": "Hardened",
        "description": "Half-Orcs are fierce and strong, with a natural affinity for combat and resilience."
    },
    "Dragonborn": {
        "race": "Dragonborn",
        "attribute_modifiers": {
            "Strength": 0,
            "Agility": 0,
            "Vigor": 0,
            "Smarts": 0,
            "Spirit": 0,
            "Pace": 0,
            "Toughness": 2,
        },
        "Hindrance": "Cold Blooded",
        "Edges": "Breath Weapon",
        "description": "Dragonborn are proud and fiery, with a deep connection to dragons and a love for battle."
    },
    "Goliath": {
        "race": "Goliath",
        "attribute_modifiers": {
            "Strength": 6,
            "Agility": 0,
            "Vigor": 0,
            "Smarts": 0,
            "Spirit": 0,
            "Pace": 0,
            "Toughness": 0
        },
        "Hindrance": "Big",
        "Edges": "Very Strong",
        "description": "Goliaths are mountain-dwelling warriors with immense strength and resilience."
    }
}


def write_pdf(char):
    reader = PdfReader("savageworlds/chargen/Savage-NPC1-DoubleSheet_fixed.pdf")
    writer = PdfWriter()
    page = reader.pages[0]
    writer.append(reader)
    writer.update_page_form_field_values(writer.pages[0],
                                        {
                                            "Concept.0": char[0]["occupation"],
                                            "Appearance.0": char[0]["ancestry"],
                                            "Hindrances 1.0": char[0]["hindrance"],
                                            "Edges Powers 1.0": char[0]["edges"],
                                            "Strength.0": char[0]["attributes"]["Strength"],
                                            "Agility.0": char[0]["attributes"]["Agility"],
                                            "Vigor.0": char[0]["attributes"]["Vigor"],
                                            "Smarts.0": char[0]["attributes"]["Smarts"],
                                            "Spirit.0": char[0]["attributes"]["Spirit"],
                                            "Pace.0": char[0]["secondary attributes"]["Pace"],
                                            "Toughness.0": char[0]["secondary attributes"]["Toughness"],
                                            "Parry.0": "2",
                                            "Weapons or Notes.0": f"{char[0]['weapon']}\n{char[0]['goods']}",
                                            "Savage Skill 1.0": "Athlethics",
                                            "Savage Skill 1 D.0": "4",
                                            "Savage Skill 2.0": "Common Knowledge",
                                            "Savage Skill 2 D.0": "4",
                                            "Savage Skill 3.0": "Notice",
                                            "Savage Skill 3 D.0": "4",
                                            "Savage Skill 5.0": "Persuasion",
                                            "Savage Skill 5 D.0": "4",
                                            "Savage Skill 4.0": "Stealth",
                                            "Savage Skill 4 D.0": "4",
                                            "Concept.1": char[1]["occupation"],
                                            "Appearance.1": char[1]["ancestry"],
                                            "Hindrances 1.1": char[1]["hindrance"],
                                            "Edges Powers 1.1": char[1]["edges"],
                                            "Strength.1": char[1]["attributes"]["Strength"],
                                            "Agility.1": char[1]["attributes"]["Agility"],
                                            "Vigor.1": char[1]["attributes"]["Vigor"],
                                            "Smarts.1": char[1]["attributes"]["Smarts"],
                                            "Spirit.1": char[1]["attributes"]["Spirit"],
                                            "Pace.1": char[1]["secondary attributes"]["Pace"],
                                            "Toughness.1": char[1]["secondary attributes"]["Toughness"],
                                            "Parry.1": "2",
                                            "Weapons or Notes.1": f"{char[1]['weapon']}\n{char[1]['goods']}",
                                            "Savage Skill 1.1": "Athlethics",
                                            "Savage Skill 1 D.1": "4",
                                            "Savage Skill 2.1": "Common Knowledge",
                                            "Savage Skill 2 D.1": "4",
                                            "Savage Skill 3.1": "Notice",
                                            "Savage Skill 3 D.1": "4",
                                            "Savage Skill 5.1": "Persuasion",
                                            "Savage Skill 5 D.1": "4",
                                            "Savage Skill 4.1": "Stealth",
                                            "Savage Skill 4 D.1": "4"
                                        })
    with open("savageworlds/chargen/Savage-NPC1-DoubleSheet_Random.pdf", "wb") as f:
        writer.write(f)


def get_random_occupation():
    return random.choice(list(occupation.keys()))


def get_random_race():
    return random.choice(list(races.keys()))


def generate_attribute_score(score: int) -> int:
    return 4 if score == 0 else score


def random_char():
    char_occupation = get_random_occupation()
    char_race = get_random_race()

    # print("Debug")
    character = {
        "occupation": char_occupation,
        "ancestry": races[char_race]["race"],
        "weapon": occupation[char_occupation]["weapon"],
        "goods": occupation[char_occupation]["trade_goods"],
        "edges": races[char_race]['Edges'],
        "hindrance": races[char_race]['Hindrance'],
        "attributes": {
            "Strength": generate_attribute_score(races[char_race]['attribute_modifiers']['Strength']),
            "Agility": generate_attribute_score(races[char_race]['attribute_modifiers']['Agility']),
            "Vigor": generate_attribute_score(races[char_race]['attribute_modifiers']['Vigor']),
            "Smarts": generate_attribute_score(races[char_race]['attribute_modifiers']['Smarts']),
            "Spirit": generate_attribute_score(races[char_race]['attribute_modifiers']['Spirit'])
        }
    }
    character["secondary attributes"] = {
            "Pace": (6 + int(races[char_race]['attribute_modifiers']['Pace'])),
            "Toughness": round((int(character["attributes"]["Vigor"])/2) + int(races[char_race]['attribute_modifiers']['Toughness']))
        }
    return character


def get_characters():
    chars = []
    for i in range(2):
        chars.append(random_char())
    return chars


write_pdf(get_characters())

# print(json.dumps(random_char(), indent=4))
