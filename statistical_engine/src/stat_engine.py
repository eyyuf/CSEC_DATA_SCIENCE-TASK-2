import math
from typing import List, Union, Tuple

class StatEngine:
    def __init__(self, data: List[Union[int, float, str, None]]):
        """
        Initializes the StatEngine with raw 1D numerical data.
        Cleans data by ensuring all elements are numeric.
        """
        if not data:
            self.data = []
        else:
            self.data = self._clean_data(data)

    def _clean_data(self, data: List) -> List[float]:
        cleaned = []
        for x in data:
            if x is None:
                continue
            try:
                val = float(x)
                cleaned.append(val)
            except (ValueError, TypeError):
                raise TypeError(f"Invalid data type encountered: {type(x).__name__} with value '{x}'")
        return cleaned

    def get_mean(self) -> float:
        if not self.data:
            raise ZeroDivisionError("Cannot calculate mean of an empty list.")
        return sum(self.data) / len(self.data)

    def get_median(self) -> float:
        if not self.data:
            raise ZeroDivisionError("Cannot calculate median of an empty list.")
        
        sorted_data = sorted(self.data)
        n = len(sorted_data)
        mid = n // 2
        
        if n % 2 == 0:
            return (sorted_data[mid - 1] + sorted_data[mid]) / 2
        else:
            return sorted_data[mid]

    def get_mode(self) -> Union[List[float], str]:
        if not self.data:
            raise ZeroDivisionError("Cannot calculate mode of an empty list.")
        
        counts = {}
        for x in self.data:
            counts[x] = counts.get(x, 0) + 1
        
        max_count = max(counts.values())
        
        if max_count == 1 and len(self.data) > 1:
            return "All values are unique."
        
        modes = [val for val, count in counts.items() if count == max_count]
        return modes

    def get_variance(self, is_sample: bool = True) -> float:
        if not self.data:
            raise ZeroDivisionError("Cannot calculate variance of an empty list.")
        
        n = len(self.data)
        if is_sample and n <= 1:
            raise ZeroDivisionError("Sample variance requires at least two data points (Bessel's correction).")
        
        mean = self.get_mean()
        sum_sq_diff = sum((x - mean) ** 2 for x in self.data)
        
        divisor = (n - 1) if is_sample else n
        return sum_sq_diff / divisor

    def get_standard_deviation(self, is_sample: bool = True) -> float:
        return math.sqrt(self.get_variance(is_sample))

    def get_outliers(self, threshold: float = 2.0) -> List[float]:
        if not self.data:
            return []
        
        mean = self.get_mean()
        std_dev = self.get_standard_deviation(is_sample=False) # Use population std dev for outlier check usually
        
        if std_dev == 0:
            return []
            
        outliers = [x for x in self.data if abs(x - mean) > threshold * std_dev]
        return outliers
