class Solution:

    def romanToInt(self, s: str) -> int:
        roman_dict = {
            "I": 1,
            "IV": 4,
            "V": 5,
            "IX": 9,
            "X": 10,
            "XL": 40,
            "L": 50,
            "XC": 90,
            "C": 100,
            "CD": 400,
            "D": 500,
            "CM": 900,
            "M": 1000
        }
        result = 0
        rom_num = 0

        while rom_num < len(s):
            if rom_num + 1 < len(s) and s[rom_num] + s[rom_num + 1] in list(roman_dict.keys()):
                result += roman_dict.get(s[rom_num] + s[rom_num + 1], 0)
                rom_num += 2
            else:
                result += roman_dict.get(s[rom_num], 0)
                rom_num += 1
        return result


if __name__ == '__main__':
    print(Solution().romanToInt('MCMXCIV'))