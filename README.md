# NumPy Complete Guide

## What is NumPy?

**NumPy (Numerical Python)** is the fundamental library for numerical computing in Python. It provides a powerful data structure called **ndarray (N-dimensional array)** that is faster and more memory-efficient than Python lists.

### Applications of NumPy
- Data Science
- Machine Learning
- Data Engineering
- Scientific Computing
- Artificial Intelligence
- Deep Learning

---

# Why NumPy?

## Python List Example

```python
numbers = [1, 2, 3, 4, 5]

result = []
for i in numbers:
    result.append(i * 2)

print(result)
```

## NumPy Array Example

```python
import numpy as np

numbers = np.array([1, 2, 3, 4, 5])

result = numbers * 2

print(result)
```

### Output

```python
[ 2  4  6  8 10]
```

NumPy performs operations much faster because arrays are stored in contiguous memory and operations are implemented in C.

---

# Creating Arrays

## 1. array()

```python
import numpy as np

arr = np.array([10, 20, 30, 40])
print(arr)
```

### Output

```python
[10 20 30 40]
```

---

## 2. zeros()

Creates an array filled with zeros.

```python
np.zeros(5)
```

### Output

```python
[0. 0. 0. 0. 0.]
```

### 2D Array

```python
np.zeros((2, 3))
```

### Output

```python
[[0. 0. 0.]
 [0. 0. 0.]]
```

---

## 3. ones()

```python
np.ones((2, 3))
```

### Output

```python
[[1. 1. 1.]
 [1. 1. 1.]]
```

---

## 4. full()

```python
np.full((2, 2), 7)
```

### Output

```python
[[7 7]
 [7 7]]
```

---

## 5. arange()

```python
np.arange(1, 11)
```

### Output

```python
[1 2 3 4 5 6 7 8 9 10]
```

### Using Step Value

```python
np.arange(0, 20, 2)
```

### Output

```python
[0 2 4 6 8 10 12 14 16 18]
```

---

## 6. linspace()

Creates evenly spaced numbers.

```python
np.linspace(1, 10, 5)
```

### Output

```python
[ 1.    3.25  5.5   7.75 10.  ]
```

---

# Array Properties

```python
arr = np.array([[1, 2, 3],
                [4, 5, 6]])
```

## shape

```python
arr.shape
```

### Output

```python
(2, 3)
```

---

## ndim

```python
arr.ndim
```

### Output

```python
2
```

---

## size

```python
arr.size
```

### Output

```python
6
```

---

## dtype

```python
arr.dtype
```

### Output

```python
int64
```

---

# Reshaping Arrays

## reshape()

```python
arr = np.arange(1, 13)

new_arr = arr.reshape(3, 4)

print(new_arr)
```

### Output

```python
[[ 1  2  3  4]
 [ 5  6  7  8]
 [ 9 10 11 12]]
```

---

# Indexing and Slicing

```python
arr = np.array([10, 20, 30, 40, 50])
```

## Access Element

```python
arr[0]
```

### Output

```python
10
```

---

## Slice Array

```python
arr[1:4]
```

### Output

```python
[20 30 40]
```

---

# Mathematical Operations

```python
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
```

## Addition

```python
a + b
```

### Output

```python
[5 7 9]
```

---

## Subtraction

```python
a - b
```

### Output

```python
[-3 -3 -3]
```

---

## Multiplication

```python
a * b
```

### Output

```python
[ 4 10 18]
```

---

## Division

```python
a / b
```

### Output

```python
[0.25 0.4  0.5 ]
```

---

# Statistical Methods

```python
arr = np.array([10, 20, 30, 40, 50])
```

## Mean

```python
np.mean(arr)
```

### Output

```python
30
```

---

## Median

```python
np.median(arr)
```

### Output

```python
30
```

---

## Sum

```python
np.sum(arr)
```

### Output

```python
150
```

---

## Minimum Value

```python
np.min(arr)
```

### Output

```python
10
```

---

## Maximum Value

```python
np.max(arr)
```

### Output

```python
50
```

---

## Standard Deviation

```python
np.std(arr)
```

---

# Aggregation Methods

```python
arr = np.array([[1, 2, 3],
                [4, 5, 6]])
```

## Sum of All Values

```python
arr.sum()
```

---

## Row-wise Sum

```python
arr.sum(axis=1)
```

### Output

```python
[ 6 15]
```

---

## Column-wise Sum

```python
arr.sum(axis=0)
```

### Output

```python
[5 7 9]
```

---

# Random Module

## Random Integers

```python
np.random.randint(1, 100, 5)
```

### Example Output

```python
[12 45 78 23 90]
```

---

## Random Floats

```python
np.random.rand(3)
```

### Example Output

```python
[0.34 0.72 0.15]
```

---

# Filtering Data

```python
arr = np.array([10, 20, 30, 40, 50])
```

## Values Greater Than 25

```python
arr[arr > 25]
```

### Output

```python
[30 40 50]
```

---

# Sorting Arrays

```python
arr = np.array([50, 20, 10, 40, 30])

np.sort(arr)
```

### Output

```python
[10 20 30 40 50]
```

---

# Frequently Asked Interview Questions

## What is ndarray?

`ndarray` is a multidimensional array object provided by NumPy. It is the core data structure used for storing and manipulating numerical data.

---

## Why is NumPy Faster Than Python Lists?

- Stores data in contiguous memory locations.
- Implemented in C.
- Supports vectorized operations.
- Requires less memory.

---

## Difference Between arange() and linspace()

### arange()

Uses a step size.

```python
np.arange(1, 10, 2)
```

### Output

```python
[1 3 5 7 9]
```

---

### linspace()

Uses the number of values to generate.

```python
np.linspace(1, 10, 5)
```

### Output

```python
[ 1.    3.25  5.5   7.75 10.  ]
```

---

# Most Important NumPy Methods

| Method | Description |
|----------|-------------|
| `array()` | Create an array |
| `zeros()` | Create array filled with zeros |
| `ones()` | Create array filled with ones |
| `full()` | Create array with custom value |
| `arange()` | Generate sequence with step size |
| `linspace()` | Generate evenly spaced values |
| `reshape()` | Change dimensions of array |
| `mean()` | Calculate average |
| `median()` | Calculate median |
| `sum()` | Calculate total sum |
| `min()` | Find minimum value |
| `max()` | Find maximum value |
| `std()` | Calculate standard deviation |
| `sort()` | Sort array elements |
| `unique()` | Return unique values |
| `random.randint()` | Generate random integers |
| `random.rand()` | Generate random float values |

---

# Topics to Focus on for Interviews

✅ Array Creation

✅ Indexing and Slicing

✅ Reshaping Arrays

✅ Vectorized Operations

✅ Broadcasting

✅ Aggregation Functions

✅ Statistical Methods

✅ Filtering and Boolean Indexing

✅ Random Number Generation

---

# Installation

```bash
pip install numpy
```

# Import NumPy

```python
import numpy as np
```

---

## Author

Created for learning NumPy fundamentals and interview preparation.

Happy Coding! 🚀
