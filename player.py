import entities
import copy
import random
from rich.console import Console

console = Console()

class Player():

    def __init__(self, 
            max_health: int, 
            energy: int = 0, 
            energy_per_turn: int = 3,
            deck: list = None,
            hand: list = None,
            discard_pile: list = None,
            exhaust_pile: list = None,
            draw_strength: int = 5,
            gold: int = 99,
            relics: list = None
        ):


        # permanent values
        self.alive = True
        self.max_health = max_health
        self.health = max_health
        self.gold = gold
        self.deck = deck
        self.relics = relics if relics is not None else []


        # relics (int (in/decrement counters), true/false)


        # in combat cards
        self.card_in_play = None
        self.deck = deck if deck is not None else []
        self.hand = hand if hand is not None else []
        self.discard_pile = discard_pile if discard_pile is not None else []
        self.exhaust_pile = exhaust_pile if exhaust_pile is not None else []


        # in combat stats/info
        self.energy_per_turn = energy_per_turn
        self.draw_strength = draw_strength
        self.energy = energy
        self.target = 0     # target would be an enemy pointer
        

        # in effects (int or t/f)
        self.effects = {
            "Block": 0,
            "Strength": 0,
            "Dexterity": 0,
            "Vulnerable": 0,
            "Weak": 0
        }

    def view_deck(self, sort = False):
        # print(sorted)
        print("Deck pile:")
        if sort:
            # print("sorted deck")
            sorted_deck = sorted(self.deck, key=lambda card: card["Name"])
            print(f"{'Card Name':<15}{'Damage':<10}{'Block':<10}{'Energy':<12}")
            for card in sorted_deck:
                damage = card.get("Damage", 0)
                block = card.get("Block", 0)
                print(f"{card["Name"]:<15}{damage:<10}{block:<10}{card["Energy"]:<12}")    
        else:
            print(f"{'Card Name':<15}{'Damage':<10}{'Block':<10}{'Energy':<12}")
            for card in self.deck:
                damage = card.get("Damage", 0)
                block = card.get("Block", 0)
                print(f"{card["Name"]:<15}{damage:<10}{block:<10}{card["Energy"]:<12}")

    def view_hand(self):
        print("Hand:")
        print(f"{'Card Name':<15}{'Damage':<10}{'Block':<10}{'Energy':<12}")
        for card in self.hand:
            damage = card.get("Damage", 0)
            block = card.get("Block", 0)
            energy = card.get("Energy", 0)

            damage_text = f"[red]{damage}[/red]" 
            block_text = f"[green]{block}[/green]" 
            energy_text = f"[yellow]{energy}[/yellow]"
            console.print(f"{card["Name"]:<15}{damage_text:<21}{block_text:<25}{energy_text:<12}")

    def view_hand_combat(self):
        print(f"{'Card Name':<15}{'Damage':<10}{'Block':<10}{'Energy':<12}")
        for i, card in enumerate(self.hand):
            i += 1
            damage = card.get("Damage", 0)
            block = card.get("Block", 0)
            energy = card.get("Energy", 0)

            damage_text = f"[red]{damage}[/red]" 
            block_text = f"[green]{block}[/green]" 
            energy_text = f"[yellow]{energy}[/yellow]" 
            console.print(f"{i}. {card["Name"]:<12}{damage_text:<21}{block_text:<25}{energy_text:<12}")
            # print(f"{i}. {card["Name"]:<15}{damage:<10}{block:<10}{card["Energy"]:<12}")
        i += 1
        console.print(f"{i}. Skip")
        console.print(f"You have [yellow]{self.energy}[/yellow] Energy")

    def view_draw_pile_true(self, sort = False):
        # prints the true draw pile of what will be drawn next
        print("Draw pile:")

        if sort:
            print("sorted")
            # sorted_deck = sorted(self.deck, key=lambda card: card["Name"])
            sorted_draw = sorted(self.draw_pile, key=lambda card: card["Name"])
            print(f"{'Card Name':<15}{'Damage':<10}{'Block':<10}{'Energy':<12}")
            for i, card in enumerate(sorted_draw):
                damage = card.get("Damage", 0)
                block = card.get("Block", 0)
                energy = card.get("Energy", 0)

                damage_text = f"[red]{damage}[/red]" 
                block_text = f"[green]{block}[/green]" 
                energy_text = f"[yellow]{energy}[/yellow]"
                console.print(f"{i}. {card["Name"]:<12}{damage_text:<21}{block_text:<25}{energy_text:<12}")
        else:
            print("not sorted")
            print(f"{'Card Name':<15}{'Damage':<10}{'Block':<10}{'Energy':<12}")
            for i, card in enumerate(self.draw_pile):
                damage = card.get("Damage", 0)
                block = card.get("Block", 0)
                energy = card.get("Energy", 0)

                damage_text = f"[red]{damage}[/red]" 
                block_text = f"[green]{block}[/green]" 
                energy_text = f"[yellow]{energy}[/yellow]"
                console.print(f"{i}. {card["Name"]:<12}{damage_text:<21}{block_text:<25}{energy_text:<12}")
                # print(f"{i}. {card["Name"]:<15}{damage:<10}{block:<10}{card["Energy"]:<12}")

    # unnecessary, added to view_draw_pile w/ option true/false
    # def view_draw_pile_organized(self):
    #     # shows the player the organized draw pile (should be out of order of the true draw pile)
    #     print("view draw pile organized")
    #     for i, card in enumerate(self.draw_pile, start = 1):
    #         damage = card.get("Damage", 0)
    #         block = card.get("Block", 0)
    #         print(f"{i}. {card["Name"]:<15}{damage:<10}{block:<10}{card["Energy"]:<12}")

    def view_exhaust_pile(self):
        print("Exhaust pile:")
        print(f"{'Card Name':<15}{'Damage':<10}{'Block':<10}{'Energy':<12}")
        for card in self.exhaust_pile:
            damage = card.get("Damage", 0)
            block = card.get("Block", 0)
            print(f"{card["Name"]:<15}{damage:<10}{block:<10}{card["Energy"]:<12}")

    def view_discard_pile(self):
        print("Discard pile:")
        print(f"{'Card Name':<15}{'Damage':<10}{'Block':<10}{'Energy':<12}")
        for card in self.discard_pile:
            damage = card.get("Damage", 0)
            block = card.get("Block", 0)
            print(f"{card["Name"]:<15}{damage:<10}{block:<10}{card["Energy"]:<12}")

    def view_relic(self):
        print("Relics:")
        for relic in self.relics:
            # if case for if relic has a counter/is active/whatever
            if relic.get("Counter"):
                print(f"{relic["Name"]:<20} | Counter: {relic["Counter"]} | {relic["Effect"]}")
            print(f"{relic["Name"]:<20} | {relic["Effect"]}")

    def view_status(self):
        print(f"Player: {self.health}/{self.max_health} | Gold: {self.gold}")

    def view_status_combat(self):
        print(f"Player: {self.health}/{self.max_health} | Energy: {self.energy}")

        active_buffs = []
        for buff, count in self.effects.items():
            # print(f"{buff} + {count}")
            if count > 0:
                active_buffs.append(f"{buff}: {count}")
        # print(active_buffs)
        if active_buffs:
            print("Effects: " + " | ".join(active_buffs))


    def view_enemies(self):
        # print(len(entities.list_of_enemies))
        for enemy in entities.list_of_enemies:
            # print(f"{enemy.name:<15}: {enemy.health}/{enemy.max_health} | {enemy.intent}")
            print(enemy)



    def turn(self):
        # does 3 things, start of turn stuff (increment, decrement, and proc relevant statuses, draw cards, gain energy), player decision, end of turn things (increment, decrement, and proc statuses)
        # decision making is while loop to choose between seeing status (enemies, hp, gold, potions, relics), cards (deck, hand, draw, discard, exhaust), playing x (card, potion), end turn
        
        print("start of turn")
        self.reset()
        # self.view_draw_pile()
        self.energy += self.energy_per_turn
        self.draw_cards(self.draw_strength)

        # self.view_deck(True)
        

        i = 0
        while i < len(entities.list_of_enemies):
            entities.list_of_enemies[i].choose_move()
            i += 1
        while True:
            # print() player hp, hand, energy, 
            print("\n\n")
            self.view_status_combat()
            self.view_enemies()
            self.view_hand()
            print("choose between: \n1. Play Card \n2. Play Potion \n3. View Relics \n4. End Turn \n5. View Draw Pile" \
            "\n6. View Discard Pile \n7. View Exhaust Pile \n8. true draw pile\n")
            user_input = input()
            match user_input:
                case "1":
                    # play card, make sure card can be played, or only give options of cards that can be played
                    self.view_hand_combat()

                    user_input2 = int(input("Choose which card to play from hand (1-10)\n"))
                    user_input2 -= 1 # to 0 index it
                    if user_input2 == len(self.hand): # means they chose to skip playing a card 
                        break
                    self.play_card(user_input2) 
                case "3":
                    self.view_relic()
                case "4":
                    break
                case "5":
                    self.view_draw_pile_true()
                case "6":
                    self.view_discard_pile()
                case "7":
                    self.view_exhaust_pile()
                case "8": 
                    self.view_draw_pile_true(True)
                case "9":
                    self.view_status_combat()
                case _:
                    print("retrying")

        self.discard_hand()


    def reset(self):
        # reset temporary stuff within combat (block, counters for powers/debuffs, etc)
        self.effects["Block"] = 0

        # self.energy += self.energy_gain


    def reset_all(self):
        # reset all buffs/debuffs for new combat
        self.effects["Block"] = 0
        self.effects["Strength"] = 0
        self.effects["Dexterity"] = 0
        self.effects["Vulnerable"] = 0
        self.effects["Weak"] = 0

        self.hand = []
        self.draw_pile = []
        self.discard_pile = []
        self.exhaust_pile = []

        # self.deck = list( sorted(self.deck.items()) )
        # self.deck.sort()
        # self.deck = sorted(self.deck)
        self.set_draw_pile()




    def play_card(self, card_index):
        # attempts to play a card from current hand
        # first see if card is in hand
        # see if card is playable (if not, then tell player cannot)
        # ask player for which enemy to target or if to skip
        # if card successfully played, pop card from hand
        print(f"attempting to play {self.hand[card_index]} at {card_index}")

        if not card_index in range(len(self.hand)):
            print("You don't have this card")
            return
        # place card in discard pile then pop from hand
        # self.discard_pile.append(self.hand[card_index]) # check if this adds a copy or adds a reference. also does not necessarily need to be in play_card, could be afterwards
        self.card_is_played(self.hand.pop(card_index)) 
        

    def card_is_played(self, card):
        # plays the card, removes energy, etc etc
        self.card_in_play = card
        enemy_check = len(entities.list_of_enemies)     # if enemy dies, stop (for multi hits/aoes)

        if card.get("Name") == "Strike":
            self.attack(card["Damage"])
        if self.card_in_play.get("Name") == "Defend":
            self.defend(self.card_in_play["Block"])

        self.add_card_to_discard_pile(card)

    def card_is_resolved(self, card):
        # add card to discard/exhaust pile if/when needed
        # specific cases for specific cards/relics/powers/debuffs (afterimage or whatever)
        print("something")


    def draw_cards(self, num):
        # draw x cards. if draw pile empty, reshuffle
        print("drawing cards")
        # print("current draw pile")
        # self.view_draw_pile()
        # print("current hand")
        # self.view_hand()
        iter = 0
        while iter < num:
            if len(self.draw_pile) == 0:
                # print("reshuffling draw pile")
                self.discard_to_draw_pile()

            if len(self.draw_pile) > 0:
                # print("adding card")
                self.add_card_to_hand(self.draw_pile.pop(0))

            else:
                print("You don't have cards to draw")
            iter += 1

        # print("end draw")
        # self.view_draw_pile()
        # print("end hand")
        # self.view_hand()

    def add_card_to_hand(self, card):
        # card = copy.copy(card)
        # print(f"card added to hand is {card.get("Name")}")
        self.hand.append(card)

    def add_card_to_discard_pile(self, card):
            # card = copy.copy(card)
            # print(f"card added to discard is {card.get("Name")}")
            self.discard_pile.append(card)

    def discard_to_draw_pile(self):
        # reshuffling cards
        print(f"reshuffling cards")
        self.draw_pile.extend(self.discard_pile)
        self.discard_pile = []
        self.shuffle_draw_pile()

    def shuffle_draw_pile(self):
        random.shuffle(self.draw_pile)

    def set_draw_pile(self):
        # deep copy the deck for a new combat because dont want deck to be touched
        self.draw_pile = copy.deepcopy(self.deck)
        self.shuffle_draw_pile()


    def discard_hand(self):
        print("discarding hand")
        self.discard_pile.extend(self.hand)
        self.hand = []

        iter = 0
        length = len(self.hand)
        while iter < length:
            self.discard_pile.append(self.hand.pop(0))
            iter += 1





    def attack(self, attack):
        damage = attack + self.effects["Strength"]
        entities.list_of_enemies[self.target].receive_damage(damage)

    def defend(self, block):
        total_block = block + self.effects["Dexterity"]
        self.effects["Block"] += total_block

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


