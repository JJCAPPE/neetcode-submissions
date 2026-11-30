class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        sub = [[]]
        for num in nums:
            new = []
            for s in sub:
                new.append(s+[num])
            sub.extend(new)
        return sub