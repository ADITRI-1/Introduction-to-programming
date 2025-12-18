def print_pattern(n):
    print('*' * (2 * n))
    diamond(n-1, 1)
    print('*' * (2 * n))
def diamond(n, row):
    if row > n:
        return
    print('*' * (n - row + 1), end='')
    print(' ' * (2 * row), end='')
    print('*' * (n - row + 1))
    diamond(n, row + 1)
    if row != n:
        print('*' * (n - row + 1), end='')
        print(' ' * (2 * row), end='')
        print('*' * (n - row + 1))
n = int(input())
print_pattern(n)