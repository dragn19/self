import random as rd
dragon_hp = 200
player_hp = 100
incoming_dmg = 0
tdm_reduce = 0
dmg_taken = 0
act = ''
act_check = 0
crit_check = 0
game_end = 0

def roll():
    return rd.randint(1, 20)

print('Enemy dragon has appeared!')
dragon_turnnum = roll()
print(f'Dragon rolled {dragon_turnnum}')
player_turnnum = roll()
print(f'Player rolled {player_turnnum}')
order = []
if dragon_turnnum >= player_turnnum:
    order.append('dragon')
    order.append('player')
    order.append("end")
else:
    order.append('player')
    order.append('dragon')
    order.append("end")

while dragon_hp > 0 and player_hp > 0:
    for i in order:
        if i == 'player':
            act_check = 0
            while act_check == 0:
                tdm_reduce = 0
                act = ''
                act = input('What will you do? Attack (A)? Defend (D)?')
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
                    print(f'Current dragon hp: {dragon_hp}')
                    act_check += 1
                    if dragon_hp <= 0:
                        game_end += 1
                        break
                    else:
                        pass
                elif act.lower() == 'd':
                    tdm_reduce += 0.25
                    act_check += 1
                else:
                    print('Action undefined')
                    continue
                if game_end != 0:
                    break
            if game_end != 0:
                break
        elif i == "dragon":
            print('Dragon attacks!')
            incoming_dmg = roll()
        elif i == "end":
            if tdm_reduce != 0:
                dmg_taken = incoming_dmg * tdm_reduce
                print("Player is defending!")
            else:
                dmg_taken = incoming_dmg
            player_hp -= dmg_taken
            print(f"Player took {dmg_taken} damage.")
            print(f'Current player hp: {player_hp}')
            dmg_taken = 0
        if game_end != 0:
            break
    if game_end != 0:
        break
if player_hp > 0:
    print("You defeated the dragon!")
elif player_hp <= 0:
    print("You were defeated!")