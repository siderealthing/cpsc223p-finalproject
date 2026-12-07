# import climber
import entities
import other
# import map
# import enemy

'''
todo list
    map system (going to next encounter, ending the game)
    +/-     after battle system (card reward, next encounter (could be linked to map system?))
    +      death system (player and enemy)
    card system
        energy
        discard
        exhaust
    relic cases
    buffs/debuffs
    more cards/enemies/hard enemies/elites/bosses





'''
# todo
# map system (going to next encounter, ending the game), death system (player and enemy), 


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
        i = 0
        while i < len(entities.list_of_enemies):
            # check_if_dead = len(entities.list_of_enemies)
            entities.list_of_enemies[i].turn()
            # if check_if_dead <= len(entities.list_of_enemies()): 
            #     iter += 1
            i += 1

        # enemy turns now
        entities.check_enemy_deaths()
        if entities.active_character[0].alive == False:
            break

    if entities.active_character[0].alive == True:
        # battle won -> card reward -> next encounter
        print("yay you won")
        other.combat_finish()
        # break
    else:
        print("you died gg")
        break

        