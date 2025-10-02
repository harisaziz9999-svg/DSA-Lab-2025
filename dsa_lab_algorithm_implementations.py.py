# -*- coding: utf-8 -*-
"""
Created on Wed Oct  1 19:27:39 2025

@author: Administrator
"""

def is_palindrome(s):
    
    cleaned = ''.join(ch.lower() for ch in s if ch.isalnum())
    return cleaned == cleaned[::-1]


# ✅ Testing
if __name__ == "__main__":
    print(is_palindrome("madam"))        # True
    print(is_palindrome("racecar"))      # True
    print(is_palindrome("hello"))        # False
    print(is_palindrome("Was it a car or a cat I saw"))  # True
