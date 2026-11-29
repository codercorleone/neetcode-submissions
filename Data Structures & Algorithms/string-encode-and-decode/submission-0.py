class Solution:

    def encode(self, strs: List[str]) -> str:
        parts = []
        for s in strs:
            parts.append(f"{len(s)}#{s}")
        return "".join(parts)

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0
        n = len(s)

        while i < n:
            # Find the '#' that ends the length prefix
            j = s.index('#', i)

            # Parse the length
            length = int(s[i:j])

            # Move past '#'
            i = j + 1

            # Read exactly 'length' characters
            result.append(s[i:i + length])
            i += length

        return result
