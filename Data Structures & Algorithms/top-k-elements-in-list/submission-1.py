class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        my_map = defaultdict(int)
        for a in nums:
            my_map[a] += 1
        pq = []
        for key, val in my_map.items():
            heapq.heappush(pq, [-1*val, key])
        ans = []
        while len(pq) and k > 0:
            ans.append(heapq.heappop(pq)[1])
            k -= 1
        return ans
        
