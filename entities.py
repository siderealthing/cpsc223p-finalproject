from enemy import Enemy
from player import Player

active_character = []
list_of_enemies = []

cards = {
    "Strike": {"Name": "Strike", "Damage": 6, "Energy": 1, "Type": "Attack", "Rarity": "Common", "Info": "Deal 6 damage"},
    "Defend": {"Name": "Defend", "Block": 5, "Energy": 1, "Type": "Block", "Rarity": "Common", "Info": "Gain 5 block"}
}

enemies = {
            "Gremlin": {"Name": "Fat_Gremlin", "Health": 20, "Intentions": "Punch 6/1"}
}


def create_character():
    active_character.append( Player(max_health = 80, gold = 99, deck = []) )

def fill_enemey_list():
    encounter_list = []
    enemy = "Gremlin"
    encounter_list.append( Enemy(name = enemies[enemy].get("Name"), max_health = enemies[enemy].get("Health"), intentions = enemies[enemy].get("Intentions")) )
    return encounter_list

possible_enemy_encounters = fill_enemey_list()

def update_encounter():
    list_of_enemies.extend(possible_enemy_encounters)





