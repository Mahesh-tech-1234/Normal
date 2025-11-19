#Finding Unique Pairs
def find_pairs(lst, target):
    pairs = []
    seen = set()
    
    for num in lst:
        other = target - num
        if other in seen:
            pair = tuple(sorted((num, other)))
            if pair not in pairs:
                pairs.append(pair)
        seen.add(num)
    
    return pairs

lst = [2, 4, 3, 5, 7, 8, -1]
target = 6
print(find_pairs(lst, target))