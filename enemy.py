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
        self.alive = False

        # in combat debuffs (int)
        
        
        # in combat buffs/powers (int or t/f)
        self.block = 0
        self.strength = 0


    # move is choosen before enemy turn because thats how a turn based game works
    def choose_move(self):
        weights = [move["Weight"] for move in self.moves]

        self.intent = random.choices(self.moves, weights = weights, k = 1)[0].copy()
        print(f"the move is: {self.intent}")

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
        damage = attack + self.strength
        # weak/other stuff
        return damage

    def receive_damage(self, damage):

        if damage < self.block:
            self.block -= damage
                
        elif damage >= self.block:
            damage = damage - self.block
            self.health -= damage
            self.block = 0

        if self.health < 1:
            self.health = 0
            self.alive = False

    def buff(self, effect, amount):
        if effect == "Strength":
            self.strength += amount

    def debuff(self, effect, amount):
        if effect == "Weak":
            entities.active_character[0].weak += amount



