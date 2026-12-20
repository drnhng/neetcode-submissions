class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        charCount = [0] * 26
        if len(s) != len(t):
            return False
        for i, a in enumerate(s):
            charCount[ord(a) - ord('a')] += 1
            charCount[ord(t[i]) - ord('a')] -= 1
        for i, a in enumerate(charCount):
            if a != 0:
                return False
        return True