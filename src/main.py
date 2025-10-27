def monty_hall(switch: bool) -> bool:
    from random import shuffle, choice

    doors = ['goat', 'goat', 'car']
    shuffle(doors)

    initial_choice = choice(range(3))
    revealed_doors = [i for i in range(3) if i != initial_choice and doors[i] == 'goat']
    door_revealed = choice(revealed_doors)
    if switch:
        final_choice = [i for i in range(3) if i != initial_choice and i != door_revealed][0]
    else:
        final_choice = initial_choice

    return doors[final_choice] == 'car'

def simulate_monty_hall(trials: int = 1000) -> tuple:
    switch_wins = sum(monty_hall(switch=True) for _ in range(trials))
    stay_wins = sum(monty_hall(switch=False) for _ in range(trials))
    return switch_wins, stay_wins

if __name__ == "__main__":
    num_games = 1000
    num_wins_without_switching, num_wins_with_switching = simulate_monty_hall(num_games)
    print(f"Winning percentage without switching doors: {(num_wins_without_switching/num_games):.2%}")
    print(f"Winning percentage with    switching doors: {(num_wins_with_switching/num_games):.2%}")