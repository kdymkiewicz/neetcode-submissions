class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = []
        for s in strs:
            n = len(s)
            n_digits = len(str(n))

            prefix = ""
            for i in range(n_digits):
                prefix += "#"

            encoded.append(prefix+str(n)+s)
        
        return "".join(encoded)


    def decode(self, s: str) -> List[str]:
        decoded = []

        while s:
            incr = 0
            while s[incr] == "#":
                incr += 1

            word_start = incr * 2
            word_l = int(s[incr:word_start])

            decoded.append(s[word_start:word_start + word_l])
            s = s[word_start + word_l:]

        return decoded