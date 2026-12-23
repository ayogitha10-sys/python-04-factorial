def solve(n):
    product = 1
    for i in range(2, n + 1):
        product *= i
    return product
if __name__ == "__main__":
    print(solve(5))
