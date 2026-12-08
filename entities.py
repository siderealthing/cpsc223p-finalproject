from enemy import Enemy
from player import Player
import random

active_character = []
list_of_enemies = []

# in form:
# "Card": {"Name": "Name", "Type": ("Attack", "Block", "Debuff", "Buff", "Draw"), "Damage": int x, "Block": int y, 
# "Debuff": {"Effect": int z}, "Buff": "Effect": int a, "Hits": int b, "Target": ("Enemy" or "All Enemies"), "Draw": int c
# "Energy": int d, "Rarity": "Common/Uncommon/Rare", "Info": "info" }
cards = {
    "Just Win": {"Name": "Just Win", "Type": "Attack", "Damage": 1000, "Target": "All Enemies", "Energy": 0, "Info": "Just Win"},
    "Strike": {"Name": "Strike", "Type": ("Attack"), "Damage": 6, "Target": "Enemy", "Energy": 1, "Rarity": "Starter", "Info": "Deal 6 damage"},
    "Defend": {"Name": "Defend", "Type": "Block", "Block": 5, "Energy": 1, "Rarity": "Starter", "Info": "Gain 5 block"},
    "Iron Wave": {"Name": "Iron Wave", "Type": ("Attack", "Block"), "Damage": 5, "Block": 5, "Target": "Enemy", "Energy": 1, "Info": "Deal 5 Damage and gain 5 Block"},
    "Bash": {"Name": "Bash", "Type": ("Attack", "Debuff"), "Damage": 8, "Debuff": {"Vulnerable": 2}, "Target": "Enemy", "Energy": 2, "Rarity": "Common", "Info": "Deal  8 damage, apply 2 Vulnerable"},
    "Shockwave": {"Name": "Shockwave", "Type": "Debuff", "Debuff": {"Weak": 3, "Vulnerable": 3}, "Target": "All Enemies", "Energy": 2, "Rarity": "Uncommon", "Info": "Apply 3 Weak and 3 Vulnerable"},
    "Inflame": {"Name": "Inflame", "Type": ("Power", "Buff"), "Buff": {"Strength": 2}, "Energy": 1, "Rarity": "Uncommon", "Info": "Gain 2 Strength"},
    "Twin Strike": {"Name": "Twin Strike", "Type": "Attack", "Damage": 5, "Hits": 2, "Target": "Enemy", "Energy": 1, "Rarity": "Common", "Info": "Deal 5 damage 2 times"},
    "Cleave": {"Name": "Cleave", "Type": "Attack", "Damage": 8, "Target": "All Enemies", "Energy": 1, "Info": "Deal 8 damage to all enemies"},
    "Pommel Strike": {"Name": "Pommel Strike", "Type": ("Attack", "Draw"), "Damage": 9, "Draw": 1, "Target": "Enemy", "Energy": 1, "Rarity": "Common", "Info": "Deal 9 damage and draw 1 card"},
    "Uppercut": {"Name": "Uppercut", "Type": ("Attack", "Debuff"), "Damage": 13, "Debuff": {"Weak": 1, "Vulnerable": 1}, "Target": "Enemy", "Energy": 2, "Rarity": "Uncommon","Info": "Deal 13 damage and apply Weak and Vulnerable."},
    "Shrug It Off": {"Name": "Shrug It Off","Type": ("Block", "Draw"),"Block": 8,"Draw": 1,"Target": "None", "Energy": 1,"Rarity": "Uncommon","Info": "Gain 8 Block and draw 1 card."},
    "Bludgeon": {"Name": "Bludgeon", "Type": ("Attack"), "Damage": 32, "Target": "Enemy", "Energy": 3, "Rarity": "Rare", "Info": "Deal 32 Damage"},
    "Footwork": {"Name": "Footwork", "Type": ("Buff"), "Buff": {"Dexterity": 2}, "Energy": 1, "Rarity": "Uncommon", "Info": "Gain 2 Dexterity"}
}   

relics = {
    "Burning Blood": {"Name": "Burning Blood", "Effect": "At the end of combat, heal 6 hp"},
    "Neow's Lament": {"Name": "Newo's Lament", "Counter" : 3, "Effect": "Enemies within your first 3 combats will have 1 hp"}
}

# in form:
# "Enemy": {"Name" "Name", "Health": int x, "Moves": [List of Dict], "Weight": int y}
# "Moves": [ {"Type": ("Attack", "Multi Attack", "Block", "Buff", "Debuff"), 
#            "Damage": int z, "Hits": int a, "Buff": {"Effect": int b}, "Debuff: {"Effect": int c}"} ]
enemies = {
            "Gremlin": {"Name": "Gremlin", "Health": 20, 
                        "Moves": [
                            {"Type": "Attack", "Damage": 6, "Weight": 40}, 
                            {"Type": ("Attack", "Multi Attack"), "Damage": 3, "Hits": 2, "Weight": 30},
                            {"Type": "Buff", "Buff": {"Strength": 2}, "Weight": 20},
                            {"Type": ("Attack", "Block"), "Damage": 4, "Block": 3, "Weight": 10}]},
             "Slime": { "Name": "Acid Slime", "Health": 30,
                        "Moves": [
                            {"Type": ("Attack",), "Damage": 8, "Weight": 40},
                            {"Type": ("Debuff",), "Debuff": {"Weak": 2}, "Weight": 20},
                            {"Type": ("Attack", "Debuff"), "Damage": 5, "Debuff": {"Vulnerable": 2}, "Weight": 40}]},
            "Cultist": { "Name": "Cultist", "Health": 40,
                        "Moves": [
                            {"Type": ("Buff",), "Buff": {"Strength": 3}, "Weight": 40},
                            {"Type": ("Attack",), "Damage": 6, "Weight": 30},
                            {"Type": ("Attack", "Buff"), "Damage": 9, "Buff": {"Strength": 1}, "Weight": 30}]},
            "Bandit": { "Name": "Bandit", "Health": 22,
                        "Moves": [
                            {"Type": "Attack", "Damage": 8, "Weight": 40},
                            {"Type": ("Attack", "Multi Attack"), "Damage": 3, "Hits": 2, "Weight": 40},
                            {"Type": "Block", "Block": 6, "Weight": 20}]},
            "Slaver": { "Name": "Slaver", "Health": 30, 
                        "Moves": [
                            {"Type": "Attack", "Damage": 12, "Weight": 60},
                            {"Type": ("Attack", "Debuff"), "Damage": 7, "Debuff": ("Weak", 1)}]},
            "Jaw Worm": { "Name": "Jaw Worm", "Health": 30, 
                         "Moves": [
                             {"Type": "Attack", "Damage": 11, "Weight": 40},
                             {"Type": ("Attack", "Block"), "Damage": 7, "Block": 5, "Weight": 25},
                             {"Type": ("Block", "Buff"), "Block": 6, "Buff": {"Strength": 3}, "Weight": 25}]},
            "Gremlin Nob": {"Name": "Gremlin Nob", "Health": 50, 
                            "Moves": [
                                {"Type": "Buff", "Buff": {"Strength": 3}, "Weight": 20},
                                {"Type": ("Attack", "Debuff"), "Damage": 6, "Debuff": {"Vulnerable": 2}, "Weight": 30},
                                {"Type": "Attack", "Damage": 14, "Weight": 50}]},
}


def create_character():
    active_character.append( Player(max_health = 80) )
    for i in range(4):
        active_character[0].deck.append(cards["Strike"])
        active_character[0].deck.append(cards["Just Win"])
    active_character[0].deck.append(cards["Shockwave"])
    active_character[0].deck.append(cards["Pommel Strike"])
    active_character[0].deck.append(cards["Twin Strike"])
    active_character[0].relics.append(relics["Burning Blood"])
    # active_character[0].relics.append(relics["Neow's Lament"])

def fill_enemey_list(difficulty):
    easy_encounters = [
        ["Gremlin"],
        ["Slime"],
        ["Bandit"],
        # ["Jaw Worm"],
        # ["Gremlin", "Slime"]
    ]

    hard_encounters = [
        ["Slaver"],
        ["Jaw Worm"],
        # ["Jaw Worm", "Jaw Worm"],
        ["Gremlin", "Slime"]
    ]

    elite_encounters = [
        ["Gremlin Nob"]
    ]


    if difficulty == "Easy":
        chosen_encounter = random.choice(easy_encounters)
    if difficulty == "Hard": 
        chosen_encounter = random.choice(hard_encounters)
    if difficulty == "Elite":
        chosen_encounter = random.choice(elite_encounters)

    encounter_list = []
    for enemy_name in chosen_encounter:
        encounter_list.append(Enemy(enemy_name))
    return encounter_list


def update_encounter(stage):
    list_of_enemies.clear()

    if stage == 1:
        list_of_enemies.extend(fill_enemey_list("Easy"))
    if stage == 2:
        list_of_enemies.extend(fill_enemey_list("Hard"))
    if stage == 4:
        list_of_enemies.extend(fill_enemey_list("Elite"))

def check_enemy_deaths():
    # for i, enemy in enumerate(list_of_enemies):
    #     if enemy.alive == False:
    #         list_of_enemies.pop(i)
    #         print(f"{enemy.name} died :(")

    dead_enemies = [enemy for enemy in list_of_enemies if not enemy.alive]
    for enemy in dead_enemies:
        print(f"{enemy.name} died :(")

    list_of_enemies[:] = [enemy for enemy in list_of_enemies if enemy.alive]





