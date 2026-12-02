class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = defaultdict(list)
        for str in strs:
            arr = [0] * 26
            for i in range(len(str)):
                arr[ord("a") - ord(str[i])] += 1

            hashmap[tuple(arr)].append(str)

        return list(hashmap.values())
        