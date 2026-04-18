import itertools

def permutations_generators(n, r):
    return list(itertools.permutations(range(1, n + 1), r))

n = int(input("Enter the number of elements: "))
r = int(input("Enter the number of elements to choose: "))

print(permutations_generators(n, r))
```

```python
import math

def permutations_generators(n, r):
    return [tuple(sorted(p)) for p in itertools.permutations(range(1, n + 1), r)]

n = int(input("Enter the number of elements: "))
r = int(input("Enter the number of elements to choose: "))

print(permutations_generators(n, r))
```

```python
import math

def permutations_generators(n, r):
    result = []
    if r > n:
        return result
    if r == 0 or r == n:
        return [tuple(range(1, n + 1))]
    for i in range(n):
        m = n - i - 1
        for p in permutations_generators(m, r - 1):
            result.append((i + 1,) + p)
    return result

n = int(input("Enter the number of elements: "))
r = int(input("Enter the number of elements to choose: "))

print(permutations_generators(n, r))
