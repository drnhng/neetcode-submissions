class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        my_set = set()
        for i, a in enumerate(nums):
            if a in my_set:
                return True
            my_set.add(a)
        return False