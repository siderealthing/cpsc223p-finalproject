from enemy import Enemy
from player import Player

active_character = []
list_of_enemies = []

cards = {
    "Strike": {"Name": "Strike", "Damage": 60, "Energy": 1, "Type": "Attack", "Rarity": "Common", "Info": "Deal 6 damage"},
    "Defend": {"Name": "Defend", "Block": 5, "Energy": 1, "Type": "Block", "Rarity": "Common", "Info": "Gain 5 block"},
    "Bash": {"Name": "Bash", "Damage": 8, "Energy": 2, "Type": "Attack", "Rarity": "Common", "Info": "Deal 8 damage, apply 2 Vulnerable"},
    "Pommel Strike": {"Name": "Pommel Strike", "Damage": 9, "Energy": 1, "Type": "Attack", "Rarity": "Common", "Info": "Deal 9 damage, draw 1 card"}
}

relics = {
    "Burning Blood": {"Name": "Burning Blood", "Effect": "At the end of combat, heal 6 hp"},
    "Neow's Lament": {"Name": "Newo's Lament", "Counter" : 3, "Effect": "Enemies within your first 3 combats will have 1 hp"}
}

enemies = {
            "Gremlin": {"Name": "Test Gremlin", "Health": 20, 
                        "Moves": [
                            {"Type": "Attack", "Damage": 60, "Weight": 10}, 
                            {"Type": "Multi Attack", "Damage": 4, "Hits": 3, "Weight": 50},
                            {"Type": "Buff", "Effect": "Strength", "Amount": 2, "Weight": 20},
                            {"Type": "Multi", "Damage": 5, "Block": 5, "Debuff": "Weak", "Amount": 2, "Weight": 10}]}
}


def create_character():
    active_character.append( Player(max_health = 80, gold = 99) )
    for i in range(5):
        active_character[0].deck.append(cards["Strike"])
        active_character[0].deck.append(cards["Defend"])
    active_character[0].deck.append(cards["Bash"])
    active_character[0].relics.append(relics["Burning Blood"])
    active_character[0].relics.append(relics["Neow's Lament"])

def fill_enemey_list():
    encounter_list = []
    enemy = "Gremlin"
    # encounter_list.append( Enemy(name = enemies[enemy].get("Name"), max_health = enemies[enemy].get("Health"), intentions = enemies[enemy].get("Intentions")) )
    # encounter_list.append(Enemy(enemy))
    encounter_list.append(Enemy(enemy))
    return encounter_list

# possible_enemy_encounters = fill_enemey_list()

def update_encounter():
    list_of_enemies.extend(fill_enemey_list())

def check_enemy_deaths():
    for i, enemy in enumerate(list_of_enemies):
        if enemy.alive == False:
            list_of_enemies.pop(i)
            print(f"{enemy.name} died :(")





