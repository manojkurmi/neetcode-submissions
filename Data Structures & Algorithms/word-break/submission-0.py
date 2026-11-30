class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        
        memo = {}
        def helper(s):
            if not s:
                return True
            
            if s not in memo:
                memo[s] = False
                for word in wordDict:
                    if s.startswith(word) and helper(s[len(word):]):
                        memo[s] = True
                        break
                
            return memo[s]
        
        return helper(s)
