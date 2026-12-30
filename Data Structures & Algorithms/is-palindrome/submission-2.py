class Solution:
    def isPalindrome(self, s: str) -> bool:
        mid_point = len(s) // 2
        start = 0
        end = len(s) - 1

        result = True

        while start < end:
            if not s[start].isalnum():
                start += 1
                continue
            if not s[end].isalnum():
                end -= 1
                continue

            if s[start].lower() != s[end].lower():
                result = False
                break
            start += 1
            end -= 1

        return result
