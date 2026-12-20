class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False

        for char_s, char_t in zip(s,t):
            if s.count(char_s) != t.count(char_s) or s.count(char_t) != t.count(char_t):
                return False
            

        return True