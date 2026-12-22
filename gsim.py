# Assuming win/lose rate to be perfectly 50/50.
import random

budget = 10000 # Either lose all or win first_step
target = 100000

risk = 8 # lower values lead to high wins at high risk (reverse proportional)(later statistics will be added)

# Add an algorithm to explore all outcomes and print them as a tree and see if quitting at first win matters or not.


def chance_calc(risk):
    # Returns chance of success and failure at once
    failure = ((1/2)**risk)*100
    return failure, 100-failure # Success is the second one obv...

def first_step(risk):
    for n in range(1, budget): # Inital budget (?)
        origin = n
        total = 0
        k = 0
        while k < risk:
            total += n
            n = n * 2 # Will add different multipliers
            k += 1
            if total > budget:
                return origin - 1 # Previous one was the largest win without a crash
 

def winner(firstStep, budget, target):
    while budget < target: 
        game = random.random()
        if game < 0.5:
            budget -= firstStep
            firstStep = firstStep * 2 # type: ignore
            if budget <= 0:
                return "Lose"
            continue
        budget += firstStep
        firstStep = first_step(risk)
    
    return "Win"




firstStep = first_step(risk)
print(chance_calc(risk))
games = []

for play in range(100):
    games.append(winner(firstStep, budget, target))
print(games.count('Win')/100)