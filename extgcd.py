"""extgcd

gcd alone hides the coefficients. extgcd returns g, x, y with a*x + b*y = g.

Standard library only. No network calls.
"""
import sys

def extgcd(a, b):
    if b == 0:
        return (abs(a), 1 if a >= 0 else -1, 0)
    g, x, y = extgcd(b, a % b)
    return (g, y, x - (a // b) * y)


def modinv(a, m):
    if m <= 0:
        raise ValueError("domain")
    g, x, _y = extgcd(a % m, m)
    if g != 1:
        raise ValueError("not invertible")
    return x % m


def main():
    if len(sys.argv) > 1:
        try:
            a, b = (int(x) for x in sys.argv[1:])
            print(extgcd(a, b))
        except (ValueError, IndexError):
            sys.stderr.write("usage: python extgcd.py A B\n")
            raise SystemExit(2)
        return

    print(extgcd(30, 12))



if __name__ == "__main__":
    main()
