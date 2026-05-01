# Author: Chloe Baker
# GitHub username: bakerc27_max
# Date: 05/01/2026
# Description: Finds median of a list of numbers.

def find_median(numbers):
    """Return the median of a list of numbers."""
    
    some_num = sorted(numbers)
    length = len(some_num)
    middle = length // 2
    
    if length % 2 == 1:
        median = some_num[middle]
    else:
        median = (some_num[middle - 1] + some_num[middle]) / 2
    
    return median