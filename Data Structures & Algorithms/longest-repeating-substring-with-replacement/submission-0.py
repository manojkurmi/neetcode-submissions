class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        """
        given s with only upper case letters
        given k:
            replace k char with any other letter
        return len of max string after above operation

        in a sliding window
            maintain char freq
            replace char with 2nd most freq to others
            count the val

            => sum of non max freq
            at max k+1 key in hash map
            slide/expand/compress window on k+2 chars
            track max in hashmap

            correction: can only replace k occurance total
        """

        le = 0
        state = defaultdict(int)
        res = 0

        for ri in range(len(s)):
            # add char until k+1 char
            state[s[ri]] += 1
            while (ri-le+1-max(state.values())) > k:
                state[s[le]] -= 1
                if state[s[le]] == 0:
                    del state[s[le]]
                le += 1

            res = max(res, ri - le + 1)
        
        return res
