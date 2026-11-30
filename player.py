import entities

class Player():

    def __init__(self, 
            max_health: int, 
            energy: int = 0, 
            energy_gain: int = 3,
            deck: list = [],
            hand: list = [],
            discard_pile: list = [],
            exhaust_pile: list = [],
            draw_strength: int = 5,
            block: int = 0,
            gold: int = 0,
            relics: list = [],
            alive: bool = True,
        ):


        # permanent values
        self.alive = True
        self.max_health = max_health
        self.health = max_health
        self.gold = gold
        self.deck = deck


        # relics (int (in/decrement counters), true/false)


        # in combat cards
        self.card_in_play = None
        self.hand = [entities.cards["Strike"]]
        self.discard_pile = discard_pile
        self.exhaust_pile = exhaust_pile


        # in combat stats/info
        self.energy_gain = energy_gain
        self.draw_strength = draw_strength
        self.energy = 0
        self.target = 0     # target would be an enemy instance
        

        # in combat debuffs (int)


        # in combat buffs/powers (int or t/f)
        self.block = 0
        self.strength = 0
        self.dexterity = 0


    def turn(self):
        # does 3 things, start of turn stuff (increment, decrement, and proc relevant statuses, draw cards, gain energy), player decision, end of turn things (increment, decrement, and proc statuses)
        # decision making is while loop to choose between seeing status (enemies, hp, gold, potions, relics), cards (deck, hand, draw, discard, exhaust), playing x (card, potion), end turn
        print(self.hand)
        self.play_card( int(input("Choose a num")) )


    def play_card(self, card_index):
        # attempts to play a card from current hand
        # self.hand[card_index].

        # place card in discard pile then pop from hand
        self.discard_pile.append(self.hand[card_index])
        self.card_is_played(self.hand.pop(card_index))
        

    def card_is_played(self, card):
        self.card_in_play = card

        if self.card_in_play.get("Name") == "Strike":
            self.attack(self.card_in_play["Damage"])



    def attack(self, attack):
        damage = attack + self.strength
        entities.list_of_enemies[self.target].receive_damage(damage)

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


