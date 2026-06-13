class Solution:
    def mapWordWeights(self, words: List[str], weights: List[int]) -> str:
        result = ""
        for w in words:
            word_weight = 0
            for c in w:
                word_weight += weights[ord(c)-97]
            result += chr(122-word_weight%26)
        return result
