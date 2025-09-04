def most_fred(s):
    count = {}
    
    # Count frequency of each character
    for char in s:
        if char in count:
            count[char] += 1
        else:
            count[char] = 1
    
    max_char = ""
    max_count = 0
    
    # Find character with max frequency
    for char, coun in count.items():
        if coun > max_count:   # fixed variable name
            max_char = char 
            max_count = coun
    
    return max_char, max_count


print(most_fred("hello"))  # ('l', 2)
