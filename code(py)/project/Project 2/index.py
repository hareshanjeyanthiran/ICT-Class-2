from fractions import Fraction
import random

red   = 1
blue  = 6    
white = 3
total = red + blue + white

prob_exact = Fraction(white, total)
print("Exact probability:", prob_exact)
print("As decimal:       ", float(prob_exact))

balls = ['R'] * red + ['B'] * blue + ['W'] * white
trials = 100_000
first_white_count = 0
both_white_count  = 0

for _ in range(trials):
    first  = random.choice(balls)
    second = random.choice(balls)
    if first == 'W':
        first_white_count += 1
        if second == 'W':
            both_white_count += 1

prob_sim = both_white_count / first_white_count
print(f"\nSimulation ({trials:,} trials):")
print(f"  Estimated probability: {prob_sim:.4f}")
print(f"  (first white: {first_white_count}, both white: {both_white_count})")