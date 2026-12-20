class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        my_map = {}
        for i, a in enumerate(nums):
            looking_for = target - a
            if looking_for in my_map:
                return [my_map[looking_for], i]
            my_map[a] = i

        return [0, 0]