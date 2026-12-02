class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        temp = [[] for _ in range(len(nums) + 1)]
        hashmap = defaultdict(int)
        output = []

        for num in nums:
            hashmap[num] += 1

        for num in nums:
            if num in hashmap:
               temp[hashmap[num]].append(num)
               del hashmap[num]


        for i in range(len(temp) - 1,-1,-1):
            for j in range(0,len(temp[i])):
                output.append(temp[i][j])
                k -= 1

                if k == 0:
                    return output
                    break






        