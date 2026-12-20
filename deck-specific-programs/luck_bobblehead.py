import random

def nDx(num_dice, sides=6):
    return [random.randint(1, sides) for _ in range(num_dice)]

def tabulate_rolls(rolls, sides=6):
    counts = {i: 0 for i in range(1, sides + 1)}
    for roll in rolls:
        counts[roll] = counts.get(roll, 0) + 1
    return counts

def count_evens(rolls):
    return sum(1 for roll in rolls if roll % 2 == 0)

def count_max_rolls(rolls, sides=6):
    max_roll = sides
    return sum(1 for roll in rolls if roll == max_roll)


#get current board state
num_luck_bobbleheads = input("Enter the number of Luck Bobbleheads: ")
try:
    num_luck_bobbleheads = int(num_luck_bobbleheads)
except ValueError:
    print("Invalid input. Please enter an integer.")
    exit()

num_other_bobbleheads = input("Enter the number of other Bobbleheads: ")
try:
    num_other_bobbleheads = int(num_other_bobbleheads)
except ValueError:
    print("Invalid input. Please enter an integer.")
    exit()

num_bobbleheads = num_luck_bobbleheads + num_other_bobbleheads

available_mana = input("Enter the amount of available mana: ")
try:
    available_mana = int(available_mana)
except ValueError:
    print("Invalid input. Please enter an integer.")
    exit()

print("\nStarting simulation:\n")
#simulate rolls
sides = 6
treasures = 0
remaining_luck_bobbleheads = num_luck_bobbleheads
remaining_other_bobbleheads = num_other_bobbleheads
while remaining_luck_bobbleheads > 0:
        
    #use other bobbleheads and treasures if needed
    print(f"Current mana available: {available_mana}")    
    if available_mana <= 0 and remaining_luck_bobbleheads > 0:
        if remaining_other_bobbleheads > 0:
            remaining_other_bobbleheads -= 1
            available_mana += 1
            print("Used 1 other Bobblehead to gain 1 mana.")
        elif treasures > 0:
            treasures -=1
            available_mana += 1
            print("Used 1 treasure to gain 1 mana.")
        elif remaining_luck_bobbleheads > 1:
            remaining_luck_bobbleheads -= 1
            available_mana += 1
            print("Used 1 Luck Bobblehead to gain 1 mana.")
        else:
            print("Out of mana! No more rolls.")
            break
    
    #decrement mana and number of Luck Bobbleheads
    available_mana -= 1
    remaining_luck_bobbleheads -= 1
    print(f"Paid 1 mana and tapped 1 Luck Bobblehead to roll dice.")
    
    #roll dice and tabulate results
    rolls = nDx(num_bobbleheads, sides)
    counts = tabulate_rolls(rolls, sides)
    print(f"Roll counts: {counts}")
    
    #calculate number of treasures
    evens = count_evens(rolls)
    treasures += evens
    print(f"Number of even rolls (treasures gained): {evens}")
    print(f"Total treasures: {treasures}")
    
    #check for wincon
    maxes = count_max_rolls(rolls, sides)
    print(f"Number of {sides}'s: {maxes}")
    if maxes == 7: # DING DING DING WIN CONDITION
        print("~~~~~~~~~~~~~~~~~~~~ \nJackpot! You win.")
        break
    
    print(f"Untapped Luck Bobbleheads: {remaining_luck_bobbleheads}")
    print(f"Untapped other Bobbleheads: {remaining_other_bobbleheads}")
    print(f"Remaining treasures: {treasures}\n")