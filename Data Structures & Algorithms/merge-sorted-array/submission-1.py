class Solution:

    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        # nums1 and nums2 are alr sorted, modify nums1 in place
        i = 0 # ptr for nums1
        j = 0 # ptr for nums2
        last_idx = m # last idx of nums1 
        while i<len(nums1) and j<len(nums2):
            if nums1[i]>nums2[j]:
                for k in range(last_idx,i,-1):
                    nums1[k] = nums1[k-1]
                nums1[i]=nums2[j]
                last_idx +=1 
                j+=1
                i+=1
            else:
                i+=1
        # fill the padding with remaining nums2 numbers, dont extend
        nums1[last_idx:]=nums2[j:]
        return nums1


 





        