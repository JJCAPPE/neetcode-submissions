class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heapq.heapify_max(stones)
        while len(stones) > 1:
            x = heapq.heappop_max(stones)
            y = heapq.heappop_max(stones)
            if x != y:
                if x < y:
                    y = y - x
                    heapq.heappush_max(stones, y)
                if x > y:
                    x = x - y
                    heapq.heappush_max(stones, x)
        if len(stones) == 1:
            return stones[0]
        else:
            return 0