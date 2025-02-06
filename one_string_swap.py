class Solution(object):
    def areAlmostEqual(self, s1, s2):
        chars = []

        for char_index in range(len(s2)):
            if s1[char_index] != s2[char_index]:
                chars.append((char_index, s2[char_index]))

            if len(chars) > 2:
                return False

            elif len(chars) == 2:
                s2_modified = self.replace_characters(s2, chars[0][0], chars[1][0])
                return s1 == s2_modified


        return s1 == s2

    def replace_characters(self, s, index1, index2):
        return (s[:index1] + s[index2] +
                s[index1 + 1:index2] +
                s[index1] +
                s[index2 + 1:])

if __name__ == '__main__':
    print(Solution().areAlmostEqual( "bank", "kanb"))