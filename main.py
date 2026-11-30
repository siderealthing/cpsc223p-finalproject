# import climber
import entities
# import map
# import enemy


# logic flow:
# create player
# 	reset player for next encounter
# 	create encounter
# 		update draw list
# 		create enemies (list_of_enemies)
# 		fight
#           update turn counter
#           setup player decks (randomize draw pile)
# 			player turn
#               draw cards
# 				choose action
# 					play card
# 						set target based on type
# 							attack
# 							buff
#                           deck manipulation
#                       discard card
#                   play potion
#               update decks
# 			enemy(s) turn
# 				choose intent
# 				play intent
# 	check player death

entities.update_encounter()
entities.create_character()
print(entities.list_of_enemies)

while True:
    # map loop (reset player (empty hand, discard, exhaust piles and place deck into draw pile for the upcoming fight) )
    while( len(entities.list_of_enemies) > 0):
        # combat loop
        # just update turn counter, alternate turns, update character/enemy status, end when either player dies or no more enemies (pop enemies as they die)
        entities.active_character[0].turn()
        entities.list_of_enemies[0].turn()

        