import random

# ASCII Art representations of the dice faces
dice_art = {
    1: ("┌─────────┐", "│         │", "│    ●    │", "│         │", "└─────────┘"),
    2: ("┌─────────┐", "│  ●      │", "│         │", "│      ●  │", "└─────────┘"),
    3: ("┌─────────┐", "│  ●      │", "│    ●    │", "│      ●  │", "└─────────┘"),
    4: ("┌─────────┐", "│  ●   ●  │", "│         │", "│  ●   ●  │", "└─────────┘"),
    5: ("┌─────────┐", "│  ●   ●  │", "│    ●    │", "│  ●   ●  │", "└─────────┘"),
    6: ("┌─────────┐", "│  ●   ●  │", "│  ●   ●  │", "│  ●   ●  │", "└─────────┘")
}

def roll_dice():
    num_dice = int(input("How many dice would you like to roll? "))
    rolls = [random.randint(1, 6) for _ in range(num_dice)]
    
    # Print the dice side-by-side
    for row in range(5):
        for roll in rolls:
            print(dice_art[roll][row], end="  ")
        print()
    print(f"Total Rolled: {sum(rolls)}")

roll_dice()