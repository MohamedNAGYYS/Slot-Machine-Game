# === Slot Machine Game ===
# Steps to build: 

import random, time, os

# 1. get_bet(balance):
def get_bet(balance):
    while True:
        # Step 1: Ask the user to enter their bets
        # Step 2: Make sure that they enter a valid number
        try:
            bet = int(input("\nHow much do you want to bet: "))
            

            # Step 3: Check if they entered a bet <= their balances
            if balance < bet:
                print("You don't have enough balance! Try again")
                time.sleep(1)

            elif bet <= 0:
                print('Your bet must be positive.')
                time.sleep(1)
            
            else:
                # Step 4: Return bet
                return bet

        except ValueError:
            print('Enter a valid number please! Try again.')
            time.sleep(1)
            

# 2. spin()
def spin():
    # Step 1: Display shapes to the user
    shapes = ["🍟", "🍳", "🧀", "🥗", "🥙", "🥪", "🎉", "🥚", "❌", "✅"]
    # Step 2: Create user's list to get the random shapes from computer
    user_list = []
    
    # Step 3: While through if len of user's list != 3
    input("\nPress 'Enter' to spin...")
    while len(user_list) != 3:
        computer_choice = random.choice(shapes)
        time.sleep(1)
        # Append computer's choice to user's list
        user_list.append(computer_choice)
        print(user_list)
    # Step 6: Return user's list
    return user_list

# 3. check_result(symbols)
def check_result (symbols):
    # Step 1: Take first item of symbols parameters
    # Step 2: Check: If it's repeated 3 times, return user wins. Else, return user loses
       
    if symbols.count(symbols[0]) == 3:
        return 'User wins'
    elif symbols.count(symbols[0]) == 2 or symbols.count(symbols[1]) == 2 or symbols.count(symbols[2]) == 2:
        return 'Not bad'
    else:
        return 'User loses'
    
# 4. update_balance(balance, bet, result)
def update_balance(balance, bet, result):
    # Step 1: Check if result == 'user wins', balance += bet * 2. Else, balance -= bet
    if result == 'User wins':
        balance += bet * 2
    
    elif result == 'Not bad':
        balance += bet * 0.5
    
    else:
        balance -= bet 
    print(f'Your balance now: {balance}')
    # Step 2: Return balance
    return balance

# 5. save_results(name, balance)
def save_winners(name, balance):
    # Step 1: Open a file that is for winners, append name and balance to that file
    with open('slot_machine_winners.txt', 'a') as file:
        file.write(f"{name} | {balance}")
        file.write('\n')

def save_losers(name, balance):
    # Step 1: Open a file that is for winners, append name and balance to that file
    with open('slot_machine_losers.txt', 'a') as file:
        file.write(f"{name} | {balance}")
        file.write('\n')

# 6. main()
def main():
    time.sleep(1)
    # Step 1: A welcome msg to the user
    print("\n=== Welcome to Slot Machine Game ===")
    
    # Step 2: Take their names in a variable. 
    name = input('Enter your name please: ').capitalize()
    time.sleep(1)
    print(f'Welcome, {name}')
    time.sleep(1)

    # Step 3: balance = any number
    try:
        balance = int(input('How much do you have: '))
        print(f'Your balance is: {balance}')
        time.sleep(1)
    except ValueError:
        print('Enter a valid number please!')
        time.sleep(1)

    # Step 4: While True: 
    while True:
        print('\n1. Play Slot Machine Game')
        print('2. View Winners and Losers')
        print('3. Exit')

        try:
            choice = int(input('\nEnter your choice: '))
            if choice not in [1,2,3]:
                print('Please enter 1, 2, or 3.')

            else:





                if choice == 1:
                    # Step 5: bet = get_bet(balance), symbols = spin(), result = check_results(symbols).
                    bet = get_bet(balance)
                    symbols = spin()
                    result = check_result(symbols)
                    
                    # Step 6: Check if result == 'user wins', print a good msg and call update_balance(balance, bet, result), and save_results(). Else, ...
                    if result == 'User wins':
                        print('Congratulations! You won this round.')
                        balance = update_balance(balance, bet, result)
                        
                    elif result == 'Not bad':
                        print('Not bad!')
                        balance = update_balance(balance, bet, result)

                    else:
                        print('Oops! Better luch next time.')
                        balance =  update_balance(balance, bet, result)

                    # Step 7: Ask a questions 'Do you wanna play again? '. If no, break
                    while True:
                        play_again = input('\nDo you want to play again? (yes or no):  ').lower()
                        if play_again not in ['yes', 'no']:
                            print('Invalid choice! Try again.')
                            time.sleep(1)
                        else:
                            break

                    
                    if play_again == 'yes':
                        print(f"Okay, let's continue...")
                        time.sleep(1)
                    else:
                        time.sleep(1)
                        print(f"Thanks for playing, {name}. Your final balance is: {balance}")
                        time.sleep(1)
                        if result == 'User wins':
                            save_winners(name, balance)
                        else:
                            save_losers(name, balance)
                        break
                    
                elif choice == 2:
                    if os.path.exists('slot_machine_winners'):
                        with open('slot_machine_winners.txt', 'r') as file:
                            lines = file.readlines()
                            if not lines :
                                print('No winners yet!')
                    
                            print('\n=== WINNERS ===')
                            for line in lines:
                                data = line.rstrip().split(' | ')
                                print(f'Name: {data[0]}, Balance: {data[1]}')
                    else:
                        print('No winners yet!')
                            
                    print('-' * 30)
                    if os.path.exists('slot_machine_losers.txt'):
                        with open('slot_machine_losers.txt', 'r') as file:
                            lines = file.readlines()
                            if not lines:
                                print('No losers yet!')
                            else:
                                print('=== LOSERS ===')
                                for line in lines:
                                    data = line.rstrip().split(' | ')
                                    print(f'Name: {data[0]}, Balance: {data[1]}')
                    else:
                        print('No losers yet!')

                else:
                    time.sleep(1)
                    print('Existing the game...')
                    time.sleep(1)
                    break
        except ValueError:
            print('Enter a valid number please!')

        
if __name__ == '__main__':
    main()
