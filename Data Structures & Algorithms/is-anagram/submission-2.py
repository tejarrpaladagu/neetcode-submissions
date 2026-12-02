class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        arr1 = [0] * 26
        arr2 = [0] * 26

        for i in range(0,len(s)):
            arr1[ord("a") - ord(s[i])] += 1
            arr2[ord("a") - ord(t[i])] += 1

        
        return arr1 == arr2

        