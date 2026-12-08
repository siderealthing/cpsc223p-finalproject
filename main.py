import entities
import other



entities.create_character()
player = entities.active_character[0]
current_stage = 1
other.card_reward(3)

while player.alive and current_stage <= 4:
    # map loop (reset player (empty hand, discard, exhaust piles and place deck into draw pile for the upcoming fight) )
    # map is easy encounter -> hard encounter -> rest site -> elite -> end

    player.health = 50
    if current_stage == 3:
        other.rest_site()
    else:
        entities.update_encounter(current_stage)
        player.reset_all()
    
    while player.alive and len(entities.list_of_enemies) > 0:
        # combat loop
        # just update turn counter, alternate turns, update character/enemy status, end when either player dies or no more enemies (pop enemies as they die)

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
    else:
        print("You died!")
        break

        