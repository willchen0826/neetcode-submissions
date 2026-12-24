class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = {}

        for element in strs:
            key = "".join(sorted(element))

            if key in seen:
                seen[key].append(element)
                continue

            seen[key] = [element]
        
        return list(seen.values())