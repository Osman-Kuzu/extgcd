# extgcd

Extended Euclidean algorithm. Returns `g, x, y` such that `a*x + b*y = g` and `g = gcd(a, b)`.

```python
import extgcd

extgcd.extgcd(30, 12)  # (6, 1, -2)   because 30*1 + 12*(-2) = 6
extgcd.extgcd(7, 3)    # g == 1, and 7*x + 3*y == 1
```

`python extgcd.py` prints:

```
(6, 1, -2)
```

## What it does

Recursive Euclid. The base case `b == 0` returns `(|a|, sign(a), 0)`, so the gcd is never negative. Each step swaps the coefficients the usual way: if `(b, a % b)` gave `(g, x, y)`, then `(a, b)` gets `(g, y, x - (a // b) * y)`.

## Run the tests

```
python -m unittest test_extgcd.py
```

Both tests check Bézout's identity, not just the gcd.

## Limits

No modular inverse helper. If `g == 1` you already have the inverse of `a` mod `b` in `x`, but the function does not wrap it. Negative inputs fall out of the recursion. They are not covered by extra cases yet. Standard library only.

MIT.
## Arguments

```
python extgcd.py 30 12
```

```
(6, 1, -2)
```

No arguments still prints the example above.

`modinv(a, m)` returns `x` with `(a * x) % m == 1` when `gcd(a, m)` is 1, and raises otherwise.

```
python -c "import extgcd; print(extgcd.modinv(3, 7))"
```

```
5
```
