class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        map = {}
        i = 0
        for num in nums:
            diff = target - nums[i]
            if diff in map:
                return [map[diff], i]
            map[num] = i 
            i += 1
        return