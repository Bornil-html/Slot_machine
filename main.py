import random

def spin_row():
    symbols = ["$", "7", "★", "♦", "♣"]
    result = []
    for symbol in range(3):
        result.append(random.choice(symbols))
    return result

def print_row(row):
    print("***************")
    print(" | ".join(row))
    print("***************")


def points(row, bet):
    if row[0] == row[1] == row[2]:
        if row[0] == '$':
            return bet * 2
        elif row[0] == '7':
            return bet * 3
        elif row[0] == '♦':
            return bet * 4
        elif row[0] == '♣':
            return bet * 10
        elif row[0] == '★':
            return bet * 20
    else:
        return 0
        
        
balance = 100
isrunning = True

print("*********************")
print("SLOT MACHINE")
print("Symbols: $ 7 ★ ♦ ♣")
print("*********************")

while isrunning:
    print(f"Your balance: ${balance}")
    bet = input("Enter your betting amount: $")
    if not bet.isdigit():
        print("Enter a valid amount!")
        continue
    bet = int(bet)
    if bet <= 0:
        print("Amount cannot be less than or equal to zero!")
        continue
    elif bet > balance:
        print("Insufficient balance!")
        continue

    balance -= bet

    row = spin_row()
    print_row(row)

    payout = points(row, bet)
    if payout > 0:
        print(f"YOU WON ${payout}!")
        balance += payout
    else:
        print("You lost this round")
        print(f"Your current balance ${balance}")

    play_again = input("Play again? (y/n): ").lower()
    if play_again != 'y':
        print("Thanks for playing!")
        isrunning = False
    else:
        continue 
    
    


