def main():
	player = 1
	stones = 20
	while stones >0:
		print(f"There are {stones} stones remaining")
		remove = int(input(f"Player {player} will you remove 1 or 2 stones? "))
		while remove !=1 and remove != 2:
			print("Please enter 1 or 2")
			remove = int(input(f"Player {player} will you remove 1 or 2 stones? "))
		stones = stones - remove
		if player == 1:
			player = 2
		else:
			player = 1
	if player == 1:
			print("Player 1 won!")
	else:
			print("Player 2 won!")
			
			
if __name__ == '__main__':
	main()