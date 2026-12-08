import entities
from other import get_int_input
import copy
import random


class Player():

    def __init__(self, 
            max_health: int, 
            energy: int = 0, 
            energy_per_turn: int = 3,
            deck: list = None,
            hand: list = None,
            draw_pile: list = None,
            discard_pile: list = None,
            exhaust_pile: list = None,
            draw_strength: int = 5,
            relics: list = None
        ):


        # permanent values
        self.alive = True
        self.max_health = max_health
        self.health = max_health
        self.deck = deck
        self.relics = relics if relics is not None else []


        # relics (int (in/decrement counters), true/false)


        # in combat cards
        self.deck = deck if deck is not None else []
        self.hand = hand if hand is not None else []
        self.draw_pile = draw_pile if draw_pile is not None else []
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
            print(f"{'Card Name':<25}{'Damage':<10}{'Block':<10}{'Energy':<12}")
            for card in sorted_deck:
                damage = card.get("Damage", 0)
                block = card.get("Block", 0)
                print(f"{card["Name"]:<25}{damage:<10}{block:<10}{card["Energy"]:<12}")    
        else:
            print(f"{'Card Name':<25}{'Damage':<10}{'Block':<10}{'Energy':<12}")
            for card in self.deck:
                damage = card.get("Damage", 0)
                block = card.get("Block", 0)
                print(f"{card["Name"]:<15}{damage:<10}{block:<10}{card["Energy"]:<12}")

    def view_hand(self):
        print("Hand:")
        print(f"{'Card Name':<25}{'Damage':<10}{'Block':<10}{'Energy':<12}")
        for card in self.hand:
            damage = card.get("Damage", 0)
            block = card.get("Block", 0)
            energy = card.get("Energy", 0)

            print(f"{card["Name"]:<25}{damage:<10}{block:<10}{energy:<12}")

    def view_hand_combat(self):
        print(f"{'Card Name':<25}{'Damage':<10}{'Block':<10}{'Energy':<12}{'Info'}")
        for i, card in enumerate(self.hand):
            i += 1
            damage = card.get("Damage", 0)
            block = card.get("Block", 0)
            energy = card.get("Energy", 0)

            damage_text = f"[red]{damage}[/red]" 
            block_text = f"[green]{block}[/green]" 
            energy_text = f"[yellow]{energy}[/yellow]" 
            print(f"{i}. {card["Name"]:<25}{damage:<10}{block:<10}{energy:<12}{card["Info"]}")
        i += 1
        print(f"{i}. Skip")
        print(f"You have {self.energy} Energy")

    def view_draw_pile(self, sort = False):
        # prints the true draw pile of what will be drawn next
        print("Draw pile:")

        if sort:
            # print("sorted")
            # sorted_deck = sorted(self.deck, key=lambda card: card["Name"])
            sorted_draw = sorted(self.draw_pile, key=lambda card: card["Name"])
            print(f"{'Card Name':<25}{'Damage':<10}{'Block':<10}{'Energy':<12}")
            for i, card in enumerate(sorted_draw):
                i += 1
                damage = card.get("Damage", 0)
                block = card.get("Block", 0)
                energy = card.get("Energy", 0)

                print(f"{i}. {card["Name"]:<22}{damage:<10}{block:<10}{energy:<12}")
        else:
            # print("not sorted")
            print(f"{'Card Name':<25}{'Damage':<10}{'Block':<10}{'Energy':<12}")
            for i, card in enumerate(self.draw_pile):
                i += 1
                damage = card.get("Damage", 0)
                block = card.get("Block", 0)
                energy = card.get("Energy", 0)

                print(f"{i}. {card["Name"]:<25}{damage:<10}{block:<10}{energy:<12}")


    # def view_exhaust_pile(self):
    #     print("Exhaust pile:")
    #     print(f"{'Card Name':<15}{'Damage':<10}{'Block':<10}{'Energy':<12}")
    #     for card in self.exhaust_pile:
    #         damage = card.get("Damage", 0)
    #         block = card.get("Block", 0)
    #         print(f"{card["Name"]:<15}{damage:<10}{block:<10}{card["Energy"]:<12}")

    def view_discard_pile(self):
        print("Discard pile:")
        print(f"{'Card Name':<25}{'Damage':<10}{'Block':<10}{'Energy':<12}")
        for card in self.discard_pile:
            damage = card.get("Damage", 0)
            block = card.get("Block", 0)
            print(f"{card["Name"]:<25}{damage:<10}{block:<10}{card["Energy"]:<12}")

    def view_relic(self):
        print("Relics:")
        for relic in self.relics:
            # if case for if relic has a counter/is active/whatever
            if relic.get("Counter"):
                print(f"{relic["Name"]:<20} | Counter: {relic["Counter"]} | {relic["Effect"]}")
            print(f"{relic["Name"]:<20} | {relic["Effect"]}")

    def view_status(self):
        print(f"Player: {self.health}/{self.max_health}")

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
        if not entities.list_of_enemies:
            print("No Enemies Remain")
            return

        for enemy in entities.list_of_enemies:
            # print(f"{enemy.name:<15}: {enemy.health}/{enemy.max_health} | {enemy.intent}")
            print(enemy)

        print()
        



    def turn(self):
        # does 3 things, start of turn stuff (increment, decrement, and proc relevant statuses, draw cards, gain energy), player decision, end of turn things (increment, decrement, and proc statuses)
        # decision making is while loop to choose between seeing status (enemies, hp, gold, potions, relics), cards (deck, hand, draw, discard, exhaust), playing x (card, potion), end turn
        
        # print("start of turn")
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
            print("choose between: \n1. Play Card \n2. End Turn \n3. View Draw Pile" \
            "\n4. View Discard Pile \n5. View Deck")
            # user_input = input()
            user_input = get_int_input("Enter a num\n", 1, 8)
            # print(f"user input is {user_input} and type is {type(user_input)}")
            match user_input:
                case 1:
                    # play card, make sure card can be played, or only give options of cards that can be played
                    if not self.hand:
                        print("You have no cards in hand")
                        continue

                    self.view_hand_combat()

                    card_choice = get_int_input("Choose a card to play or skip\n", 1, len(self.hand) + 1)

                    if card_choice == len(self.hand) + 1:
                        print("You chose to skip playing a card")
                        continue

                    self.play_card(card_choice - 1)

                case 2:
                    break
                case 3:
                    self.view_draw_pile()
                case 4:
                    self.view_discard_pile()
                case 5:
                    self.view_deck(True)
                case 6:
                    self.view_hand()
                case 7:
                    self.view_hand_combat()
                # case 7:
                #     self.view_status_combat()
                case _:
                    print("retrying")

        self.discard_hand()


    def reset(self):
        # reset temporary stuff within combat (block, counters for powers/debuffs, etc)
        self.effects["Block"] = 0
        self.energy = 0

        # self.energy += self.energy_gain


    def reset_all(self):
        # reset all buffs/debuffs for new combat
        # print("reseting all")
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
        

        if not 0 <= card_index < len(self.hand):
            print("You don't have this card")
            return
        
        # print(f"attempting to play {self.hand[card_index]} at {card_index}")
        # print(f"hand length is {len(self.hand)}")
        
        card = self.hand[card_index]

        if self.energy < card["Energy"]:
            print("You don't have enough energy")
            return

        target = None
        target_type = card.get("Target", "None")

        # Only ask for a target if the card targets one enemy
        if target_type == "Enemy":
            target = self.target_enemy()

            if target is None:
                print("Card cancelled")
                return


        self.card_is_played(card, target)
        self.energy -= card["Energy"]
        # self.discard_pile.append(self.hand.pop(card_index))
        played_card = self.hand.pop(card_index)
        self.discard_pile.append(played_card)

        

    def card_is_played(self, card, target):
        # plays the card, removes energy, etc etc
        types = card["Type"]
        target_type = card.get("Target", "None")

        hp_start = self.health
        end_msg = ""

        if "Attack" in types:
            if target_type == "Enemy":
                hp_start = target.health
                
                self.attack_enemy(card["Damage"], target, card.get("Hits", 1))
                damage_taken = hp_start - target.health

                end_msg += f"The {target.name} has taken {damage_taken} damage"
            elif target_type == "All Enemies":
                self.attack_all_enemies( card["Damage"],card.get("Hits", 1) )

        if "Block" in types:
            self.defend(card["Block"])

        if "Debuff" in types:
            # self.apply_debuff(card["Debuff"])
            if target_type == "Enemy":
                self.apply_debuff(card["Debuff"], target)
            elif target_type == "All Enemies":
                self.apply_debuff_all_enemies(card["Debuff"])

        if "Buff" in types:
            self.apply_buff(card["Buff"])

        if "Draw" in types:
            self.draw_cards(card["Draw"])

        
        


    def target_enemy(self):
        if not entities.list_of_enemies:
            return None

        while True:
            # print("Choose an enemy to target (0 to cancel):")

            for i, enemy in enumerate(entities.list_of_enemies):
                end_msg = ""
                # print(f"{i+1}. {enemy.name} ({enemy.health}/{enemy.max_health})")
                end_msg += f"{i+1}. {enemy.name} ({enemy.health}/{enemy.max_health})"
                if enemy.effects["Block"] > 0:
                    end_msg += f" Block: {enemy.effects["Block"]}"
                print(end_msg)

            skip = len(entities.list_of_enemies) + 1
            print(f"{skip}. Skip")

            user_input = get_int_input("Pick an enemy or skip\n", 1, skip)

            if user_input == skip:
                return None

            if 1 <= user_input <= len(entities.list_of_enemies):
                return entities.list_of_enemies[user_input-1]

            print("Invalid option")
            





    def draw_cards(self, num):
        # draw x cards. if draw pile empty, reshuffle
        # print("drawing cards")
        # print("current draw pile")
        # self.view_draw_pile()
        # print("current hand")
        # self.view_hand()
        iter = 0
        while iter < num:
            if len(self.hand) >= 10:
                print("Your hand is full! You can't draw anymore cards")
                break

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
        # print("discarding hand")
        self.discard_pile.extend(self.hand)
        self.hand.clear()

        # iter = 0
        # length = len(self.hand)
        # while iter < length:
        #     self.discard_pile.append(self.hand.pop(0))
        #     iter += 1





    def attack_enemy(self, damage, target, hits = 1):
        # damage1 = attack + self.effects["Strength"]
        # entities.list_of_enemies[self.target].receive_damage(damage1)

        # if target still exists
        if target not in entities.list_of_enemies:
            return

        # target = entities.list_of_enemies[self.target]

        for i in range(hits):
            if target not in entities.list_of_enemies:
                break

            damage_dealt = self.attack(damage)
            target.receive_damage(damage_dealt)

            entities.check_enemy_deaths()

            if not entities.list_of_enemies:
                break


    def attack_all_enemies(self, damage, hits = 1):
        for enemy in entities.list_of_enemies[:]:
            if enemy.alive:
                self.attack_enemy(damage, enemy, hits)
            

    def attack(self, damage):
        damage += self.effects["Strength"]
        if self.effects["Weak"] > 0:
            damage *= 0.75

        return max(0, int(damage))


    def defend(self, block):
        total_block = block + self.effects["Dexterity"]
        self.effects["Block"] += total_block

    def apply_debuff(self, debuffs, target):
        if target not in entities.list_of_enemies:
            return
        
        for debuff, counter in debuffs.items():
            target.effects[debuff] += counter

    def apply_debuff_all_enemies(self, debuffs):
        for enemy in entities.list_of_enemies[:]:
            self.apply_debuff(debuffs, enemy)

    def apply_buff(self, buffs):
        for buff, counter in buffs.items():
            self.effects[buff] += counter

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

    def decrement_effects(self):
        for effect, counter in self.effects:
            if effect in ["Strength", "Dexterity"]:
                continue
            if counter > 0:
                self.effects[effect] -= 1

    def heal(self, heal_value):
        print(f"healing {heal_value}")
        prev = self.health
        self.health = min(self.max_health, self.health + heal_value)
        print(f"health went from {prev} to {self.health}")