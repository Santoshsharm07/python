def permu_str(s):
    if len(s) <=1:
        return [s]
    
    res = []
    for i in range(len(s)):
        cur_char = s[i]
        remaining = s[:i] + s[i+1:]
        for p in permu_str(remaining):
            new.append(cur_char + p)
    return new 

print(permu_str("abc"))  # ['abc', 'acb', 'bac', 'bca', 'cab', 'cba']