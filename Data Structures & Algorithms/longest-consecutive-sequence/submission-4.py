class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # [2,3,4,4,5,10,20]
        # [0,1,1,2,3,4,5,6]
        [-1.-1]
        sorted_nums = sorted(nums)
        length = len(sorted_nums)
        if length == 0:
            return 0
        
        result = 0

        count = 1
        for i in range(1, length):
            if sorted_nums[i-1] + 1 == sorted_nums[i]:
                count += 1
            elif sorted_nums[i-1] == sorted_nums[i]:
                continue
            else:
                result = max(result, count)
                count = 1

        result = max(result, count)
        return result
