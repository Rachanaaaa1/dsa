from typing import List

class Duplicates:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set()
        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False

if __name__ == "__main__":
    input_str = input("Enter numbers separated by spaces: ")
    nums = list(map(int, input_str.strip().split()))

    checker = Duplicates()
    result = checker.hasDuplicate(nums)

    if result:
        print("Duplicates found.")
    else:
        print("All elements are unique.")
