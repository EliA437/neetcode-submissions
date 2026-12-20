class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        bool_s = True
        bool_t = True

        for char in s:
            if s.count(char) != t.count(char):
                bool_s = False
        for char in t:
            if t.count(char) != s.count(char):
                bool_t = False
        
        if bool_s == False or bool_t == False:
            return False

        return True