'''
Day 02 We do 3

This program prints the Game title
asks the user for the Name of the Player
displays the name
asks player to enter the position and print it
'''

game_title="Snakes and Ladders"
print(game_title)
print("Two players race to square 100")
first_player_name=input("Enter the First Player :")
second_player_name=input("Enter the Second Player : ")
print("First Player : " + first_player_name)
print("Second Player : " + second_player_name)
player_position=int(input("Enter player die [1-6] : "))
print(f"Player roll: {player_position}")
