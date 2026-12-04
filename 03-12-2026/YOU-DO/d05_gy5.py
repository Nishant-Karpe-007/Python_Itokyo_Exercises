'''
Day 02 You do 5

This program prints the Game title
asks the user for the Name of the Player
displays the name
asks player to enter the position and print it
asks player to enter the position of the Computer and print it
prints the Setup and roll, Player names and Player roll
added print player one vs player two match up text
added Starting positions in the of the player and the computer
added goal_square postion and variable
added active side variable as user who entered the name first
added next turn and following turn
'''

game_title="Snakes and Ladders"
print(game_title)
print("Two players race to square 100")
first_player_name=input("Enter the First Player : ")
second_player_name=input("Enter the Second Player : ")
print("First Player : " + first_player_name)
print("Second Player : " + second_player_name)
player_die_value=int(input("Enter player die [1-6] : "))
print(f"Player roll: {player_die_value}")
computer_die_value=int(input("Enter computer die [1-6] : "))
print(f"Computer roll: {computer_die_value}")
print("Setup and rolls")
print(f"First Player : {first_player_name}")
print(f"Second Player : {second_player_name}")
print(f"Player roll: {player_die_value}")
print(f"Computer roll: {computer_die_value}")
print(f"Matchup: {first_player_name} vs {second_player_name}")
print("Starting Positions")
player_position,computer_position = 0, 0
print(f"{first_player_name} : {player_position}")
print(f"{second_player_name} : {computer_position}")
GOAL_SQUARE = 100
print(f"Goal square : {GOAL_SQUARE}")
active_side=first_player_name
print(f"Next turn : {first_player_name}")
print(f"Computer roll: {computer_die_value}")
print(f"Next turn: {active_side} (die {player_die_value})")
print(f"Following turn: {second_player_name} (die {computer_die_value})")
