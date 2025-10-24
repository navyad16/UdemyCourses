import random
def roll_dice():
    dice1=random.randint(1,6)
    dice2=random.randint(1,6)
    return dice1,dice2

def display_result(dice1,dice2):
    print(f"You need a {dice1} and a {dice2}.total:{dice1+dice2}")

def main():
    while True:
        print("\n Virtual Dice Roller")
        roll=input("Press ENTER to roll the dice or 'q' to quit:")
        if roll.lower()=="q":
            print("Exiting the dice roller")
            break
        dice1,dice2=roll_dice()
        display_result(dice1,dice2)

if __name__=="__main__":
    main()