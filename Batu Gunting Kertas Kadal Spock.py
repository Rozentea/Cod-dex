import random

print('================================''\n')
print('Rock Paper Scissors Lizard Spock''\n')
print('================================''\n')
'\n'
print('1) ✊''\n'
      '2) ✋''\n'
      '3) ✌️''\n'
      '4) 🦎''\n'
      '5) 🖖''\n')

player = 0
CPU = 0

player = int(input('Pilih Angka Berapa: '))
CPU = random.randint(1,5)
if player == 1:
    player_emoji = '✊'
elif player == 2:
    player_emoji = '✋'
elif player == 3:
    player_emoji = '✌️'
elif player == 4:
    player_emoji = '🦎'
elif player == 5:
    player_emoji = '🖖'

if CPU == 1:
    cpu_emoji = '✊'
elif CPU == 2:
    cpu_emoji = '✋'
elif CPU == 3:
    cpu_emoji = '✌️'
elif CPU == 4:
    cpu_emoji = '🦎'
elif CPU == 5:
    cpu_emoji = '🖖'
    
'\n'
print(f'Kamu pilih {player_emoji}')
print(f'Bot pilih {cpu_emoji}')

if player == CPU:
    print('DRAW')
elif player == 1 and CPU == 4 or player == 1 and CPU == 3:
    print('Kamu Menang!!')
elif player == 2 and CPU == 1 or player == 2 and CPU == 5:
    print('Kamu Menang!!')
elif player == 3 and CPU == 2 or player == 3 and CPU == 4:
    print('Kamu Menang!!')
elif player == 4 and CPU == 5 or player == 4 and CPU == 2:
    print('Kamu Menang!!')
elif player == 5 and CPU == 3 or player == 5 and CPU == 1:
    print('Kamu Menang!!')
else:
    print('Kamu kalah')