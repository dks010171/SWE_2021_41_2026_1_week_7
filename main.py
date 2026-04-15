from typing import List

def twoSum(nums: List[int], target: int) -> List[int]:
    history = {}
    for i, num in enumerate(nums):
        need_num = target - num
        if need_num in history:
            return [history[need_num], i]
        history[num] = i
    return []