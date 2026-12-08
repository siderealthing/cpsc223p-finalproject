import entities
import random

class Enemy():
    def __init__(self, enemy_type):
        data = entities.enemies[enemy_type]
        # name, 
        # max_health: int, 
        # intentions: None,
        # alive: bool = True,

        # stats
        # self.name = name
        # self.alive = False
        # self.health = max_health
        # self.max_health = max_health
        # self.intentions = intentions        # will be str in format Hit: "int", MultiHit: "(int x int)", Buff: "str", Debuff: "(str, int), Heal: "int"
        # self.move = None                    # will be one of the given intentions (int (attack) or str (de/buff))

        self.name = data["Name"]
        self.max_health = data["Health"]
        self.moves = data["Moves"]

        self.intent = None
        self.health = self.max_health
        self.alive = True

        # in combat effects
        self.effects = {
                    "Block": 0,
                    "Strength": 0,
                    "Dexterity": 0,
                    "Vulnerable": 0,
                    "Weak": 0
                }

    def __repr__(self):
        return f"enemy is {self.name:<15} hp: {self.max_health:<15} alive: {self.alive:<15} moves: {self.moves}"

    def __str__(self):
        intention = ""
        types = self.intent["Type"]

        if "Attack" in types:
            if "Multi Attack" in types:
                intention += f"Attacks for {self.intent['Damage']} x {self.intent['Hits']}  "
            else:
                intention += f"Attacks for {self.intent['Damage'] + self.effects["Strength"]}  "

        if "Block" in types:
            intention += f"Blocks for {self.intent['Block'] + self.effects["Dexterity"]}  "

        if "Buff" in types:
            buffs = self.intent["Buff"]
            buff_str = ", ".join(
                f"{effect} +{counter}" for effect, counter in buffs.items()
            )
            intention += f"Buffs: {buff_str}  "

        if "Debuff" in types:
            debuffs = self.intent["Debuff"]
            debuff_str = ", ".join(
                f"{effect} +{counter}" for effect, counter in debuffs.items()
            )
            intention += f"Debuffs: {debuff_str}  "

        active_effects = []
        for effect, count in self.effects.items():
            if count > 0:
                active_effects.append(f"{effect}: {count}")
        effects_str = " | ".join(active_effects)

        if not effects_str:
            effects_str = "None"

        return (
            f"{self.name:<15} ({self.health}/{self.max_health}) | {intention}\n"
            f"{self.name} Effects: {effects_str}"
        )



    # move is choosen before enemy turn because thats how a turn based game works
    def choose_move(self):
        weights = [move["Weight"] for move in self.moves]

        self.intent = random.choices(self.moves, weights = weights, k = 1)[0].copy()
        # print(f"the move is: {self.intent}")

    def turn(self):
        # start of turn, do action, end of turn 
        # unfinished
        self.effects["Block"] = 0
        self.action(self.intent)


    def action(self, action):
        # unfinished
        types = action["Type"]
        player = entities.active_character[0]
        if "Attack" in types:
            damage = action["Damage"]

            if "Multi Attack" in types:
                for i in range(action["Hits"]):
                    if not player.alive:
                        break

                    damage_dealt = self.attack(damage)
                    player.receive_damage(damage_dealt)
            else:
                damage_dealt = self.attack(damage)
                player.receive_damage(damage_dealt)
        if "Block" in types:
            self.defend(action["Block"])
        if "Buff" in types:
            self.buff(action["Buff"])
        if "Debuff" in types:
            self.debuff(action["Debuff"])


            
        



    def attack(self, attack):
        damage = attack + self.effects["Strength"]
        # weak/other stuff
        if self.effects["Weak"] > 0:
            damage *= 0.75
        return int(damage)

    def defend(self, block):
        total_block = block + self.effects["Dexterity"]
        self.effects["Block"] += total_block

    def receive_damage(self, damage):
        

        if self.effects["Vulnerable"] > 0:
            damage *= 1.5

        damage = int(damage)

        if damage < self.effects["Block"]:
            self.effects["Block"] -= damage
                
        elif damage >= self.effects["Block"]:
            damage = damage - self.effects["Block"]
            self.health -= damage
            self.effects["Block"] = 0

        if self.health < 1:
            self.health = 0
            self.alive = False

        

        entities.check_enemy_deaths()



    def buff(self, buffs):
        for effect, counter in buffs.items():
            self.effects[effect] += counter
        # if effect == "Strength":
        #     self.effects["Strength"] += amount

    def debuff(self, debuffs):
        for effect, counter in debuffs.items():
            entities.active_character[0].effects[effect] += counter
        # if effect == "Weak":
        #     entities.active_character[0].weak += amount



