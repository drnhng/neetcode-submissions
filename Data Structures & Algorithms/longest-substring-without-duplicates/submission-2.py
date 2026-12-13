class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        ans = 0
        start = 0
        curr_length = 0
        my_set = set()
        for end, a in enumerate(s):
            if a in my_set:
                while a in my_set:
                    my_set.remove(s[start])
                    start += 1
                    curr_length -= 1
            my_set.add(a)
            curr_length +=1
            ans = max(ans, curr_length)

        return ans
