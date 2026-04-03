import math

def solve(a, b, c):

    d = b**2 - 4*a*c
    #По дискриминанту вычисляем два корня
    x1 = (-b - math.sqrt(d))/(2*a)
    x2 = (-b + math.sqrt(d))/(2*a)
    #Пишем корни по возрастанию
    root_min = min(x1,x2)
    root_max = max(x1,x2)

    return root_min, root_max

print(*solve(1, -4, -5))
print(*solve(-2, 7, -5))
print(*solve(1, 2, 1))
