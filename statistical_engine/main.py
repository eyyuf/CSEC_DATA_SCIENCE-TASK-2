import json
import os
from src.stat_engine import StatEngine
from src.monte_carlo import simulate_crashes, explain_lln

def run_salary_analysis():
    print("--- Part 1: Salary Analysis ---")
    data_path = os.path.join("data", "sample_salaries.json")
    
    with open(data_path, "r") as f:
        salaries = json.load(f)
    
    engine = StatEngine(salaries)
    
    print(f"Dataset Size: {len(engine.data)}")
    print(f"Mean Salary: ${engine.get_mean():,.2f}")
    print(f"Median Salary: ${engine.get_median():,.2f}")
    print(f"Standard Deviation (Sample): ${engine.get_standard_deviation(is_sample=True):,.2f}")
    
    outliers = engine.get_outliers(threshold=2)
    print(f"Outliers (> 2 Std Devs): {outliers}")
    print("\n")

def run_monte_carlo():
    print("--- Part 2: Monte Carlo Simulation (Server Crashes) ---")
    days_list = [10, 100, 1000]
    results = {}
    
    for days in days_list:
        prob = simulate_crashes(days)
        results[days] = prob
        print(f"Simulated crash probability over {days:5} days: {prob:.4f} (Theoretical: 0.0450)")
    
    print(explain_lln(results))

if __name__ == "__main__":
    # Ensure we are in the right directory or provide context
    # Usually run from statistical_engine/
    run_salary_analysis()
    run_monte_carlo()
