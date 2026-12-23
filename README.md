# 04 · Factorial

Multiply the integers from 1 through a nonnegative n.

**Try first** — What will `solve(5)` return? Write your guess before opening the solution.

<details>
<summary>Solution and line-by-line walkthrough</summary>

```python
def solve(n):
    product = 1
    for i in range(2, n + 1):
        product *= i
    return product
if __name__ == "__main__":
    print(solve(5))
```

**Returned value** — `120`

1. `def solve(n):` — Define a function called solve. Its inputs are n.
2. `product = 1` — Start at one because multiplying by one preserves a value.
3. `for i in range(2, n + 1):` — Visit 2 through n. For zero or one there are no steps.
4. `product *= i` — Replace product with product times i.
5. `return product` — Return the accumulated product.
6. `if __name__ == "__main__":` — Run the example only when this file is launched directly.
7. `print(solve(5))` — Call solve with the example values and display what it returns.

</details>

## Practice

1. Predict `solve(0)`.
2. How do you get 6! from 5!?

<details>
<summary>Check your answers</summary>

1. `1`
2. Multiply 120 by 6 to get 720.

</details>

## Run it

With Python 3.10 or newer, run `python solution.py` in this folder. Change the last line to try your own input. Run `python test_solution.py` to check both examples.

[Original practice link](https://www.geeksforgeeks.org/problems/factorial5739/1)

This is a standalone learning exercise. Online judges may use a different function signature or input format.
