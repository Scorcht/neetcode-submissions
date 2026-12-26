class Solution:

    def encode(self, strs: List[str]) -> str:
        code = ""
        for key in strs:
            code = code + str(len(key)) + "#" + key
        return code
    def decode(self, s: str) -> List[str]:
        x = 0
        lst = []
        real = s
        while len(real) > 0:
            count = int(real[0:real.index("#")])
            lst.append(real[real.index("#") + 1: real.index("#") + count + 1])
            real = real[real.index("#") + count + 1:]
        return lst
