
def find_longest_palindrome(res:str, resLen:int, l:int, r:int, s:str):

    while l >=  0 and r < len(s) and s[l] == s[r]: # If left is not negative, r smaller then len of s and both charater at l and s are same
        # Check if len of r and l is greater then current reslen
        if (r - l + 1) > resLen:
            res = s[l  : r+1] # new res
            resLen = r-l+1 # new len

        l -= 1 # move left
        r += 1 # move right
    return res, resLen
    

def longest_palindrome(s:str):
    res  = ""
    resLen = 0
    
    for i in range(len(s)):
        l, r = i, i # Odd
        res, resLen = find_longest_palindrome(res, resLen, l, r, s)

        l,r = i, i+1  #Even
        res, resLen = find_longest_palindrome(res, resLen, l, r, s)
    return res