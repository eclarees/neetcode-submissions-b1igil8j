# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:

    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        ans = [] 
        # use i as the tracker 
        for i in range(len(pairs)):
            j = i-1 
            # use j to compare and swap (j, j+1) -> swap continuously for each round 
            while j>=0 and pairs[j].key>pairs[j+1].key: 
                pairs[j] , pairs[j+1] = pairs[j+1], pairs[j]
                j-=1
            # append to ans aft each swap round
            ans.append(pairs.copy())
        print(ans)
        return ans


