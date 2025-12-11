a, b = map(int, input().split())

carry = 0
found = False

while a > 0 or b > 0:
    x = a % 10
    y = b % 10

    total = x + y + carry

    if total >= 10:
        carry = 1
        found = True
    else:
        carry = 0

    a //= 10
    b //= 10

if found:
    print("Yes")
else:
    print("No")