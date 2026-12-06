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
#   check all enemy death (if so, begin card reward, go to next encounter)

entities.update_encounter()
entities.create_character()
# print(entities.list_of_enemies)

while True:
    # map loop (reset player (empty hand, discard, exhaust piles and place deck into draw pile for the upcoming fight) )
    # entities.active_character[0].set_draw_pile()
    entities.active_character[0].reset_all()
    while( len(entities.list_of_enemies) > 0):
        # combat loop
        # just update turn counter, alternate turns, update character/enemy status, end when either player dies or no more enemies (pop enemies as they die)
        # print("turn start!")
        entities.active_character[0].turn()
        # print("its my turn now!")
        entities.list_of_enemies[0].turn()

        