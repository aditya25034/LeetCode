class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        hash_map = {}
        for i in arr:
            hash_map[i] = hash_map.get(i , 0) +1
        count =1
        for i in hash_map:
            if hash_map[i] == 1:
                if count == k:
                    return i
                count += 1

        return ""