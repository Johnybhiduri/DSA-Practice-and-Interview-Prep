
from typing import List


def twoSum(nums: List[int], target: int) -> List[int]:
        seen = {}
        result = []
        for i in range(len(nums)):
            diff  =  target - nums[i]
            if diff in seen.keys():
                result  = [seen[diff], i]
                return result
            
            seen[nums[i]] = i
            
        return result