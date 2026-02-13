from pypdf import PdfReader, PdfWriter
import os
import json
import random


def load_occupation_data():
    with open(f"{os.getcwd()}/savageworlds/SavageNPCGenerator/occupations.json", "r") as o:
        occupation = json.load(o)
    return occupation


def load_race_data():
    with open(f"{os.getcwd()}/savageworlds/SavageNPCGenerator/races.json", "r") as r:
        races = json.load(r)
    return races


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


def main():
    print("Currently Working DIR:  ", os.getcwd())
    # print(json.dumps(random_char(), indent=4)) # For debugging
    write_pdf(get_characters())


if __name__ == "__main__":
    races = load_race_data()
    occupation = load_occupation_data()
    main()
