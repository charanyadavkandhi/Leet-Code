class Solution:
    def search(self, nums: list[int], target: int) -> bool:
        n=len(nums)
        l=0
        r=n-1

        while l<r:
            mid=(l+r)//2
            if nums[mid]==target:
                return True

            if nums[l]==nums[mid]==nums[r]:
                l+=1
                r-=1
            elif nums[l]<=nums[mid]: # left sorted
                
                if nums[l]<=target<nums[mid]:
                    r=mid-1
                else:
                    l=mid+1
            else: # right sorted

                if nums[mid]<target<=nums[r]:
                    l=mid+1
                else:
                    r=mid-1

        if nums[l]==target:
            return True
        else:
            return False