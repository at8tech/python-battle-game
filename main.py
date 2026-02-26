import random

ENEMY_HEALTH = 50
PLAYER_HEALTH = 50
NUMBER_OF_POTIONS = 3
SKIP_TURN = False

print("*** Python Battle Game ***")

while True:
    # Player turn
    if SKIP_TURN:
        print("You skip your turn...")
        SKIP_TURN = False
    else:
        user_choice = ""
        while user_choice not in ["1", "2"]:
            user_choice = input("Do you want to attack (1) or use a potion (2)? ")

        if user_choice == "1":  # Attack
            your_attack = random.randint(5, 10)
            ENEMY_HEALTH -= your_attack
            print(f"You dealt {your_attack} damage to the enemy ⚔️")

        elif user_choice == "2" and NUMBER_OF_POTIONS > 0:  # Potion
            potion_health = random.randint(15, 50)
            PLAYER_HEALTH += potion_health
            NUMBER_OF_POTIONS -= 1
            SKIP_TURN = True
            print(f"You recovered {potion_health} health ❤️ ({NUMBER_OF_POTIONS} potions left)")
        else:
            print("You have no potions left...")
            continue

    if ENEMY_HEALTH <= 0:
        print("You won the battle! 🏆")
        break

    # Enemy attack
    enemy_attack = random.randint(5, 15)
    PLAYER_HEALTH -= enemy_attack
    print(f"The enemy dealt {enemy_attack} damage to you ⚔️")

    if PLAYER_HEALTH <= 0:
        print("You lost the battle... 💀")
        break

    # Stats
    print(f"Your health: {PLAYER_HEALTH}")
    print(f"Enemy health: {ENEMY_HEALTH}")
    print("-" * 50)

print("Game over.")