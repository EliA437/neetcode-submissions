class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean_s = ''
        for c in s:
            if c.isalnum():
                clean_s += c
        clean_s = clean_s.lower()

        p1 = 0
        p2 = len(clean_s) - 1
        while (p2 > p1):
            if clean_s[p1] != clean_s[p2]:
                return False
            p1 += 1
            p2 -= 1
        return True

