# py-math-utils

A lightweight collection of pure-Python utilities for basic statistical calculations and sequence analysis, built with zero external dependencies.

## Features

- Arithmetic mean and median
- Sample and population variance
- Standard deviation
- Simple moving average

## Usage

```python
from stats_helper import mean, median, moving_average

data = [10, 20, 30, 40, 50]
print(mean(data))              # 30.0
print(median(data))            # 30.0
print(moving_average(data, 3)) # [20.0, 30.0, 40.0]
```

## Running Tests

```bash
python -m unittest discover -v
```
