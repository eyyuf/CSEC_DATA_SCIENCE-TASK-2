# Statistical Engineering & Simulation Assessment

## Project Overview
This project implements a robust, pure-Python statistical engine (`StatEngine`) and a Monte Carlo simulation tool. It is designed to handle raw numerical data, perform various statistical calculations from scratch, and demonstrate the Law of Large Numbers (LLN) through a startup server failure scenario.

## Mathematical Logic

### Variance Calculation
The `StatEngine` implements two types of variance:
1.  **Population Variance ($\sigma^2$):** Calculated as $\frac{\sum (x_i - \mu)^2}{N}$.
2.  **Sample Variance ($s^2$):** Uses **Bessel’s correction** ($N-1$) to provide an unbiased estimate of the population variance from a sample: $\frac{\sum (x_i - \bar{x})^2}{N-1}$.

### Median Logic
To handle the Even vs. Odd constraint for the median:
-   **Odd number of elements:** The list is sorted, and the middle element is returned.
-   **Even number of elements:** The list is sorted, and the average of the two middle elements is returned.

## Setup Instructions
1.  Clone this repository.
2.  Ensure you have Python 3.x installed.
3.  Navigate to the `statistical_engine` directory.

## Running the Analysis
To run the main analysis and simulations:
```bash
python main.py
```

## Testing
To execute the unit test suite:
```bash
python -m unittest tests/test_stat_engine.py
```

## Acceptance Criteria Checklist
- [x] **Pure Python:** Only built-in libraries used.
- [x] **Multi-modal Mode:** Handles multiple modes and unique value cases.
- [x] **Variance Options:** Supports both population and sample variance.
- [x] **Data Cleaning:** Handles mixed types and `None` gracefully.
- [x] **Error Handling:** Prevents `ZeroDivisionError` on empty lists.
- [x] **Outlier Detection:** Identifies points beyond a specific standard deviation threshold.
- [x] **Monte Carlo Simulation:** Accurately simulates crash probability over variable intervals.
- [x] **LLN Interpretation:** Provides clear explanation of statistical phenomena.
