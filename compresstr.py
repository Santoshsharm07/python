def compress_str(s):
    compress_res = []
    count = 1
    
    for i in range(1, len(s)):
        if s[i] == s[i-1]:
            count += 1
        else:
            compress_res.append(s[i-1] + str(count))
            count = 1
    
    # Add the last group
    compress_res.append(s[-1] + str(count))
    
    return "".join(compress_res)


print(compress_str("aaabbccccd"))  # a3b2c4d1
