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
        if self.intent["Type"] == "Multi":
            if "Damage" in self.intent:
                intention += f"Attacks for {self.intent["Damage"]}  "
            if "Block" in self.intent:
                intention += f"Blocks for{self.intent["Block"]}  "
            if "Debuff" in self.intent:
                intention += f"Debuffs  "
        
        elif self.intent["Type"] == "Attack":
            intention += f"Attacks for {self.intent["Damage"]}"
        elif self.intent["Type"] == "Multi Attack":
                intention += f"Attacks for {self.intent["Damage"]}x{self.intent["Hits"]}"
        elif self.intent["Type"] == "Block":
            intention += f"Blocks"
        elif self.intent["Type"] == "Buff":
            intention += f"Buffs"
        elif self.intent["Type"] == "Debuff":
            intention += f"Debuffs"

        
            

        return f"{self.name:<10} ({self.health}/{self.max_health}) | {intention}"


    # move is choosen before enemy turn because thats how a turn based game works
    def choose_move(self):
        weights = [move["Weight"] for move in self.moves]

        self.intent = random.choices(self.moves, weights = weights, k = 1)[0].copy()
        # print(f"the move is: {self.intent}")

    def turn(self):
        # start of turn, do action, end of turn 
        # unfinished
        self.action(self.intent)


    def action(self, action):
        # unfinished

        match action["Type"]:
            case "Attack":
                damage = self.attack(action["Damage"])
                entities.active_character[0].receive_damage(damage)
            case "Multi Attack":
                for i in range(action["Hits"]):
                    damage = self.attack(action["Damage"])
                    entities.active_character[0].receive_damage(damage)
            case "Buff":
                self.buff(action["Effect"], action["Amount"])

            case "Debuff":
                self.debuff(action["Effect"], action["Amount"])
        



    def attack(self, attack):
        damage = attack + self.effects["Strength"]
        # weak/other stuff
        return damage

    def receive_damage(self, damage):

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

    def buff(self, effect, amount):
        if effect == "Strength":
            self.effects["Strength"] += amount

    def debuff(self, effect, amount):
        if effect == "Weak":
            entities.active_character[0].weak += amount



