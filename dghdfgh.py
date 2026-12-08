def max_mid(n):
    arr = [-1,n,-1]
    current = best = arr[0]
    for x in arr[1:]:
        if current <0: current = x
        else: current = current + x
        if current > best: best = current
    return best

n = int(input("Enter a number: "))
guess = input(f"What is the max mid of {n}?: ")
print(f"max mid = {max_mid(n)}, your guess: {guess}")

