class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        table_s = {}
        table_t = {}

        for char in s:
            if char in table_s:
                table_s[char] += 1
            else:
                table_s[char] = 1
        
        for char in t:
            if char in table_t:
                table_t[char] += 1
            else:
                table_t[char] = 1
        
        if table_s == table_t:
            return True
        else:
            return False
        

        