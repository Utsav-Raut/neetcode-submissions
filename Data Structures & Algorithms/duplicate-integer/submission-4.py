class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        record_keep=[]
        for i in nums:
            if i in record_keep:
                return True
            else:
                record_keep.append(i)
        return False