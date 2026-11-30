import entities

class Enemy():
    def __init__(self, 
        name, 
        max_health: int, 
        intentions: None,
        alive: bool = True,
        ):


        # stats
        self.name = name
        self.alive = False
        self.health = 0
        self.intentions = intentions        # will be str in format Hit: "int", MultiHit: "(int x int)", Buff: "str", Debuff: "(str, int), Heal: "int"
        self.move = None                    # will be one of the given intentions (int (attack) or str (de/buff))


        # in combat debuffs (int)
        
        
        # in combat buffs/powers (int or t/f)
        self.block = 0
        self.strength = 0


    # move is choosen before enemy turn because thats how a turn based game works
    def choose_move(self):
        # based on possible intentions and current state, choose a random ish move
        # 
        
        self.move = None

    def turn(self):
        # start of turn, do action, end of turn 
        self.action(self.move)





    def action(self, action):

        if action == int:
            entities.active_character[0].receive_damage(self.attack(action))
        
        # elif self.action == str:
        #     if "Block" in action:
        #         #self.blocking()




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




