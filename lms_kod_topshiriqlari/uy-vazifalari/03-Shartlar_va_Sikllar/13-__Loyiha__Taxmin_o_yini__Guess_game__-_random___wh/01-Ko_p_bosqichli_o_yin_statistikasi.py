a = []
for i in range(int(input())):
    s, k = input(), 1
    while input() != s:
        k += 1
    a.append(k)
    print(f"Round {i+1}: {k} urinish")
print(f"Jami: {sum(a)}\nEng yaxshi: {min(a)}")