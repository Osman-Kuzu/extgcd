"""extgcd

gcd alone hides the coefficients. extgcd returns g, x, y with a*x + b*y = g.

Standard library only. No network calls.
"""
def extgcd(a, b):
    if b == 0:
        return (abs(a), 1 if a >= 0 else -1, 0)
    g, x, y = extgcd(b, a % b)
    return (g, y, x - (a // b) * y)

def main():
    print(extgcd(30, 12))


if __name__ == "__main__":
    main()
