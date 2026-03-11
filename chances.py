import random, time
number_of_streaks = 0

for experiment_number in range(10000):  # Run 100,000 experiments total.
    # Code that creates a list of 100 'heads' or 'tails' values
    coin = []
    choice = ["Heads", "Tails"]
    for i in range(100):
        result = random.choice(choice)
        coin.append(result)

    streak = 1
    past = coin[0]
    
    for i in coin[1:]:
        if i == past:
            streak += 1    
            
            if streak == 6:
                number_of_streaks +=1
                break
         
        else:
            streak = 1
        
        past = i

    # Code that checks if there is a streak of 6 heads or tails in a row

print(f"{streak} ")
print('Chance of streak: %s%%' % (number_of_streaks / 100))