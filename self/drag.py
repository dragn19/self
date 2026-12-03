import random as rd
import time
import builtins
from time import sleep

dragon_hp = 200
player_hp = 100
incoming_dmg = 0
tdm_reduce = 0
dmg_taken = 0
act = ''
act_check = 0
dragon_act = 0
crit_check = 0
game_end = 0
mana = 25
mana_reduction = 0

def roll():
    return rd.randint(1, 20)
def delayed_print(*args, **kwargs):
    # Extract delay from kwargs if provided, default to 0.5 seconds
    delay = kwargs.pop('delay', 0.5)
    # Print each character with a small pause for a typing effect
    # or print the whole string then sleep. 
    # For a simple line delay:
    builtins.print(*args, **kwargs)
    time.sleep(delay)
# Replace the built-in print
print = delayed_print

print('Enemy dragon has appeared!')
order = ['dragon', 'player', 'end']

while dragon_hp > 0 and player_hp > 0:
    for i in order:
        if i == 'player':
            act_check = 0
            while act_check == 0:
                tdm_reduce = 0
                act = ''
                print(f'Current dragon HP: {dragon_hp}')
                print(f'Current player HP: {player_hp}')
                print(f'Current player mana: {mana}')
                act = input('What will you do? Attack (A)? Defend (D)? Heal (H)?')
                if act.lower() == 'a':
                    dmg = roll()
                    crit_check = rd.randint(0, 1)
                    if crit_check == 0:
                        pass
                    elif crit_check == 1:
                        dmg = dmg * 2
                        print("Landed a critical hit!")
                    print(f"Player deals {dmg} damage to dragon!")
                    dragon_hp -= dmg
                    act_check += 1
                    if dragon_hp <= 0:
                        game_end += 1
                        break
                    else:
                        pass
                elif act.lower() == 'd':
                    tdm_reduce += 0.25
                    act_check += 1
                elif act.lower() == 'h':
                    if mana < 50:
                        print("Insufficient Mana!")
                    else:
                        mana -= 50
                        player_hp += 50
                        if player_hp > 100:
                            player_hp = 100
                        print("Healed 50 HP.")
                        act_check += 1
                else:
                    print('Action undefined')
                    continue
                if game_end != 0:
                    break
            if game_end != 0:
                break
        elif i == "dragon":
            dragon_act = rd.randint(0,4)
            if dragon_act == 0:
                print('Dragon uses Fireball.')
                incoming_dmg = 15            
            elif dragon_act == 1:
                print('Dragon uses Claw Swipe.')
                incoming_dmg = 17
            elif dragon_act == 2:
                print('Dragon uses Claw Slam.')
                incoming_dmg = 20
            elif dragon_act == 3:
                print('Dragon uses Tail Swipe.')
                incoming_dmg = 13 
            elif dragon_act == 4:
                print('Dragon uses Roar.')
                mana_reduction = 20
                incoming_dmg = 0
        elif i == "end":
            if tdm_reduce != 0:
                dmg_taken = incoming_dmg * tdm_reduce
                print("Player defends!")
            else:
                dmg_taken = incoming_dmg
            player_hp -= dmg_taken
            mana += dmg_taken * 0.75 #something wrong here
            mana -= mana_reduction
            if mana < 0:
                mana = 0
            print(f"Player took {dmg_taken} damage.")
            incoming_taken = 0
            dmg_taken = 0
            mana_reduction = 0
        if game_end != 0:
            break
    if game_end != 0:
        break
if player_hp > 0:
    print("You defeated the dragon!")
elif player_hp <= 0:
    print("You were defeated!")