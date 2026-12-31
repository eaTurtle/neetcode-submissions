# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value


class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        if len(pairs) == 0:
            return []

        final_ls = [pairs[:]]
        for i in range(1, len(pairs)):

            j = i-1
            while j>=0 and pairs[j].key > pairs[j+1].key:
                pairs[j], pairs[j+1] = pairs[j+1], pairs[j] 
                j-=1

            final_ls.append(pairs[:])

        return final_ls
