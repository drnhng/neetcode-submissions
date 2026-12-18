class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        #window size - maxf <= k
        start = 0
        maxf = 0
        ans = 0
        freqCount = [0] * 26
        for end, a in enumerate(s):
            freqCount[ord(a) - ord('A')] += 1
            maxf = max(freqCount)
            #make window valid
            while (end - start + 1) - maxf > k:
                freqCount[ord(s[start]) - ord('A')] -= 1
                maxf = max(freqCount)
                start += 1
            ans = max(ans, end - start + 1)
        return ans
                
