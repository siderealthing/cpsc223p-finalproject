import entities
import random

# for like other stuff


def combat_finish():
    # give rewards (gold, card, proc relevant relics, move to next encounter)
    # random_card_reward = entities.cards["Pommel Strike"]
    # card_reward = random_card_reward["Name"]
    gold_reward = 30

    options = []
    options.append("Card Reward")
    options.append(f"Gain {gold_reward} Gold")
    options.append("View Deck")
    options.append("View Relics")
    options.append("View Map")
    options.append("Next Floor")
    
    while True:
        # print rewards and options
        for i, option in enumerate(options):
            i += 1      # to start at 1
            print(f"{i}. {option}")
        # print(f"{i+1}. Next Floor")

        user_input = int(input("Claim your rewards!\n"))
        user_input -= 1

        print(f"you chose {user_input+1} which is {options[user_input]}")
        if options[user_input] == "Card Reward":
            if card_reward(3):
                options.remove("Card Reward")
        elif "Gold" in options[user_input]:
            entities.active_character[0].gold += gold_reward
            options.pop(user_input)
            print(f"Player received {gold_reward} gold and now has {entities.active_character[0].gold}")
        elif options[user_input] == "View Deck":
            print("showing deck")
            entities.active_character[0].view_deck()
        elif options[user_input] == "View Relics":
            print("viewing relics")
        elif options[user_input] == "View Map":
            print("viewing map")
        elif options[user_input] == "Next Floor":
            print("next flooring it right now")
            next_floor()
            return
        else:
            print("try again")



def card_reward(num) -> bool:
    # returns true if pick card, false if not
    print("You gain a card! woah")
    # make num cards, show them off, let player choose 1 to add to deck/skip, then return
    options = []
    i = 0
    # while i < num:
    options.extend(random.sample( list( entities.cards ) , k=num))
    # print(options)
        # i += 1
    # print(len(options))

    while True:
        for i, card in enumerate(options):
            i += 1
            print(f"{i}. {entities.cards[card]["Name"]:<12} | {entities.cards[card]["Info"]} | Energy: {entities.cards[card]["Energy"]:<25}")
        print(f"{i+1}. Skip card")
        user_input = int(input("Pick the num of the card you want to choose\n"))
        # user_input -= 1

        if user_input == i + 1:
            print("You chose to SKIP a card!")
            return False

        # possible choices is 1,2,3... num
        # print(f"range is 1, {len(options)}")
        if user_input in range(1, len(options) + 1):
            user_input -= 1 # cause options is 0 indexed
            print(f"You added {options[user_input]} to your deck!")
            entities.active_character[0].deck.append(entities.cards[options[user_input]])
            return True
        else:
            print("That's not an option, try again")

        
def next_floor():
    print("next floor")
    entities.update_encounter()

