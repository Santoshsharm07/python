def longestsubstring(s,k):
    
    if len(s)< k:
        return 0
    
    char_count = {}
    
    for char in s:
        if char in char_count:
            char_count[char] += 1
        else:
            char_count[char] = 1
    
    for char in char_count:
        if char_count[char] < k:
            max_len = 0
            for substring in s.split(char):
                max_len = max(max_len, longestsubstring(substring, k))
            return max_len
    
    return len(s)


print(longestsubstring("aaabb",3))  # 3
print(longestsubstring("ababbc",2))  # 5    
    