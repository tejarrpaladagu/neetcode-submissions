class Solution:

    def encode(self, strs: List[str]) -> str:
        encode = []
        for str in strs:
            encode.append(f"{len(str)}#{str}")


        return "".join(encode)

    def decode(self, s: str) -> List[str]:
        output = []

        l = 0
        r = 0

        while l < len(s):
            if s[r] != "#":
                r += 1

            else:
                length = int(s[l:r])

                output.append(s[r+1:r+1+length])
                l = r+1+length
                r = l

        return output

