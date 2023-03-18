import itertools

nums = [[3,2],
[5,4],
[7,6],
[2,1],
[8,5],
[4,3],
[6,7],
[9,9],
[1,2],
[5,4],
[7,6],
[8,8],
[3,3],
[4,5],
[6,7],
[2,1],
[1,2],
[5,4],
[8,6],
[9,8]]
limit = 50

result = 0

for i in range(len(nums),0, -1):
    for ducks in itertools.combinations(nums, i):
        width = 0
        height = 0
        for duck in ducks:
            width += duck[-1]
            height += duck[0]
        if (width <= limit) & (height > result):
            result = height 
        

print(result)