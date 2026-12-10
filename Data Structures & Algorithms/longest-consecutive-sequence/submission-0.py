class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # convert arr to hashset for O(1) lookups

        hs = set(nums)
        longest = 0 
        for num in hs: 

            # Only start counting if a number is start of a sequence
            # skip if number is not start of sequence
            if num-1 not in hs:
                # if num-1 not in hs -> num is start of seq
                count = 1 

                # for every incremental number in the set, add to count 
                while num+1 in hs: 
                    count +=1 
                    num +=1
                longest = max(count,longest)
                print(longest)
        return longest





        