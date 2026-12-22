import sys

player1_position = 0
player2_position = 0
player1_start = False
player2_start = False
turn = True

while True:
    status = f"Player 1: {player1_position:2d} | Player 2: {player2_position:2d}"

    if turn:
        die_value = int(input(f"\r{status}  --> [P1 Turn] Enter die: "))
        if not player1_start:
            if die_value == 1:
                player1_start = True
                player1_position = 1
        else:
            if player1_position + die_value <= 20:
                player1_position += die_value
        turn = False
    else:
        die_value = int(input(f"\r{status}  --> [P2 Turn] Enter die: "))
        if not player2_start:
            if die_value == 1:
                player2_start = True
                player2_position = 1
        else:
            if player2_position + die_value <= 20:
                player2_position += die_value
        turn = True

    sys.stdout.write("\033[F\033[K")

    if player1_position == 20:
        print(f"\rPlayer 1: {player1_position:2d} | Player 2: {player2_position:2d}  --> Player 1 Wins!")
        break
    elif player2_position == 20:
        print(f"\rPlayer 1: {player1_position:2d} | Player 2: {player2_position:2d}  --> Player 2 Wins!")
        break
