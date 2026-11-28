class Solution:
    def minWindow(self, s: str, t: str) -> str:
        countT = Counter(t)
        window = defaultdict(int)
        le = 0
        res = [-1, -1]
        resLen = float('inf')
        have = 0

        for ri in range(len(s)):
            # add right char to window
            ch = s[ri]
            window[ch] += 1
            if ch in countT and window[ch] == countT[ch]:
                have += 1
            
            # remove char from left window
            while have == len(countT):
                # record status
                if (ri - le + 1) < resLen:
                    res = [le, ri]
                    resLen = ri - le + 1
                leftCh = s[le]
                window[leftCh] -= 1
                if leftCh in countT and window[leftCh] < countT[leftCh]:
                    have -= 1
                le += 1
        

        return s[res[0]:res[1]+1] if resLen < float('inf') else ""

            