class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        def process(text, backspace="#"):
            result = []
            for char in text:
                if char == backspace:
                    if result:
                        result.pop()
                else:
                    result.append(char)
            return ''.join(result)

        return (process(s) == process(t))
