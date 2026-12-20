class Solution:
    def checkPerm(self, s1: str, charCount: str):
        for a in s1:
            if charCount[ord(a)-ord('a')] != 0:
                return False
        return True
    def checkInclusion(self, s1: str, s2: str) -> bool:
        charCount = [0] * 26
        if len(s2) < len(s1):
            return False
        for i, a in enumerate(s1):
            charCount[ord(a)-ord('a')] += 1
            charCount[ord(s2[i])-ord('a')] -= 1
        if self.checkPerm(s1, charCount):
            return True
        start = 0
        for i in range(len(s1), len(s2)):
            #calculate
            charCount[ord(s2[start]) - ord('a')] += 1
            start += 1
            charCount[ord(s2[i]) - ord('a')] -= 1
            #checksum
            if self.checkPerm(s1, charCount):
                return True
        
        return False