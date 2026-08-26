# class Solution:
#     def shortestBeautifulSubstring(self, s: str, k: int) -> str:

#         i = 0
#         j = 0
#         c = 0
#         ans = ""

#         while i < len(s):

#             if s[i] == '1':
#                 c += 1

#             while c == k:
#                 curr = s[j:i+1]

#                 if ans == "" or len(curr) < len(ans) or \
#                    (len(curr) == len(ans) and curr < ans):
#                     ans = curr

#                 if s[j] == '1':
#                     c -= 1

#                 j += 1

#             i += 1

#         return ans

class Solution:
    def shortestBeautifulSubstring(self, s: str, k: int) -> str:

        ones = []

        # Store positions of all 1s
        for i in range(len(s)):
            if s[i] == '1':
                ones.append(i)

        # Not enough 1s
        if len(ones) < k:
            return ""

        ans = ""

        # Take every k consecutive 1s
        for i in range(len(ones) - k + 1):

            start = ones[i]
            end = ones[i + k - 1]

            curr = s[start:end + 1]

            if ans == "" or len(curr) < len(ans) or \
               (len(curr) == len(ans) and curr < ans):
                ans = curr

        return ans
