class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        res = [0, len(numbers) - 1]
        while numbers[res[0]] + numbers[res[1]] != target:
            if numbers[res[0]] + numbers[res[1]] < target:
                res[0] +=1
            elif numbers[res[0]] + numbers[res[1]] > target:
                res[1] -= 1
        res[0], res[1] = res[0]+1, res[1]+1
        return res
        