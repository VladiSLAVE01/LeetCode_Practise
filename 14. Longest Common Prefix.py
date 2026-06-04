from typing import List
class Solution:
	def longestCommonPrefix(self, strs: List[str]) -> str:
		if not strs:
			return ""
		if len(strs) == 1:
			return strs[0]

		ans = ""
		exempl = strs[0]
		for i in range(len(exempl)):
			word = exempl[i]
			for j in strs[1:]:
				if i >= len(j) or j[i] != word:
					return ans
			ans += word
		return ans