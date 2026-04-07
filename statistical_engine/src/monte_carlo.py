import random

def simulate_crashes(days: int) -> float:
    """
    Simulates server crashes over a given number of days.
    Probability of crash is exactly 4.5% (0.045).
    Returns the simulated probability (Total Crashes / Total Days).
    """
    CRASH_PROBABILITY = 0.045
    crashes = 0
    
    for _ in range(days):
        if random.random() < CRASH_PROBABILITY:
            crashes += 1
            
    return crashes / days

def explain_lln(results: dict):
    explanation = """
### Interpretation: The Law of Large Numbers (LLN)
The Law of Large Numbers states that as the number of trials increases, the experimental probability (simulated results) 
tends to get closer to the theoretical probability (4.5%).

**Why is it dangerous for the startup to use small datasets for budgeting?**
In the simulation for 10 or 100 days, you might see a crash rate significantly higher or lower than 4.5% due to random variance. 
If a startup bases its yearly budget on a 'lucky' month with zero crashes, they will be severely underfunded. 
Conversely, a 'bad' week could lead to unnecessary panic and over-budgeting. 
Only with a large dataset (like 1000+ days) does the pattern stabilize enough to reveal the true underlying risk.
    """
    return explanation
