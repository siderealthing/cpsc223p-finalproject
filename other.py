import entities
import random

# for like other stuff

def get_int_input(prompt, min_value, max_value):
    while True:
        user_input = input(prompt).strip()
        try:
            choice = int(user_input)
        except ValueError:
            print("Enter a whole number.")
            continue

        if min_value <= choice <= max_value:
            return choice

        print(f"Enter a number from {min_value} to {max_value}")


def combat_finish():
    # give rewards (gold, card, proc relevant relics, move to next encounter)

    options = []
    options.append("Card Reward")
    options.append("View Deck")
    # options.append("View Relics")
    # options.append("View Map")
    options.append("Next Floor")
    
    while True:
        # print rewards and options
        for i, option in enumerate(options):
            i += 1      # to start at 1
            print(f"{i}. {option}")
        # print(f"{i+1}. Next Floor")

        # user_input = int(input("Claim your rewards!\n"))
        user_input = get_int_input("Claim your rewards!\n", 1, len(options))
        user_input -= 1

        # print(f"you chose {user_input+1} which is {options[user_input]}")
        if options[user_input] == "Card Reward":
            if card_reward(3):
                options.remove("Card Reward")
        elif options[user_input] == "View Deck":
            print("showing deck")
            entities.active_character[0].view_deck()
        # elif options[user_input] == "View Relics":
        # #     print("viewing relics")
        # elif options[user_input] == "View Map":
            print("viewing map")
        elif options[user_input] == "Next Floor":
            # print("next flooring it right now")
            # next_floor()
            return
        else:
            print("try again")



def card_reward(num = 3) -> bool:
    # returns true if pick card, false if not
    print("You gain a card!")
    # make num cards, show them off, let player choose 1 to add to deck/skip, then return
    excluded_cards = {"Strike", "Defend", "Bash" "Just Win"}
    card_list = [card for card in entities.cards if card not in excluded_cards]

    options = []
    options.extend(random.sample( card_list , k=num))

    i = 0
    while True:
        for i, card in enumerate(options):
            i += 1
            print(f"{i}. {entities.cards[card]["Name"]:<15} | Energy: {entities.cards[card]["Energy"]:<3} | {entities.cards[card]["Info"]} | ")
        print(f"{i+1}. Skip card")
        # user_input = int(input("Pick the num of the card you want to choose\n"))
        # user_input -= 1
        user_input = get_int_input("Pick the num of the card you want to chose or skip\n", 1, len(options) + 1)

        if user_input == i + 1:
            print("You chose to SKIP a card!")
            return False

        user_input -= 1
        print(f"You added {options[user_input]} to your deck!")
        entities.active_character[0].deck.append(entities.cards[options[user_input]])
        return True

        # # possible choices is 1,2,3... num
        # # print(f"range is 1, {len(options)}")
        # if user_input in range(1, len(options) + 1):
        #     user_input -= 1 # cause options is 0 indexed
        #     print(f"You added {options[user_input]} to your deck!")
        #     entities.active_character[0].deck.append(entities.cards[options[user_input]])
        #     return True
        # else:
        #     print("That's not an option, try again")

        

        
# def next_floor():
#     print("next floor")
#     entities.update_encounter()

def rest_site():
    player = entities.active_character[0]
    heal_value = int(player.max_health * 0.3)
    player.view_status()
    user_input = get_int_input(f"Press 1 to heal {heal_value} hp\n", 1, 1)
    if user_input == 1:
        player.heal( heal_value )


