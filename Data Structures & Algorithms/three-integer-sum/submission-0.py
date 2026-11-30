class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()

        for ref in range(len(nums) - 2):
            if ref > 0 and nums[ref] == nums[ref - 1]:
                continue

            if nums[ref] > 0:
                break

            left, right = ref + 1, len(nums) - 1
            target = -nums[ref]

            while left < right:
                total = nums[left] + nums[right]

                if total == target:
                    res.append([nums[ref], nums[left], nums[right]])
                    left += 1
                    right -= 1

                    while left < right and nums[left] == nums[left - 1]:
                        left += 1

                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1

                elif total < target:
                    left += 1
                else:
                    right -= 1

        return res