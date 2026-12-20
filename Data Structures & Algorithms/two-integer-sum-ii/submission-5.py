class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        p1 = 0
        p2 = len(numbers) -1
        while p1 != p2:
            currSum = numbers[p1] + numbers[p2]
            if currSum == target:
                return [p1+1, p2+1]
            if currSum < target:
                p1 += 1
            if currSum > target:
                p2 -= 1
        return []