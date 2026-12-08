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
    exceptions/error handling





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

# entities.update_encounter()
entities.create_character()
player = entities.active_character[0]
current_stage = 1
other.card_reward(3)
# print(entities.list_of_enemies)

while player.alive and current_stage <= 4:
    # map loop (reset player (empty hand, discard, exhaust piles and place deck into draw pile for the upcoming fight) )
    # map is easy encounter -> hard encounter -> rest site -> elite -> end
    player.health = 50
    if current_stage == 3:
        # print("rest site")
        other.rest_site()
    else:
        entities.update_encounter(current_stage)
        player.reset_all()
    
    while player.alive and len(entities.list_of_enemies) > 0:
        # combat loop
        # just update turn counter, alternate turns, update character/enemy status, end when either player dies or no more enemies (pop enemies as they die)
        # print("turn start!")
        player.turn()
        entities.check_enemy_deaths()

        if not player.alive or not entities.list_of_enemies:
            break

        for enemy in entities.list_of_enemies[:]:
            if not player.alive:
                break

            if enemy.alive:
                enemy.turn()

        entities.check_enemy_deaths()

        if player.alive == False:
            break

    if player.alive == True:
        # battle won -> card reward -> next encounter
        
        if current_stage in (1,2):
            other.combat_finish()
        current_stage += 1
        print("Next Floor")
        # break
    else:
        print("You died!")
        break

        