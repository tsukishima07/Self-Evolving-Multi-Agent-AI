PRACTICE = [
    ("Write count_vowels(s): count the vowels, ignoring case.",
     "assert count_vowels('Apple')==2\nassert count_vowels('')==0"),
    ("Write sum_even(nums): the sum of the even numbers.",
     "assert sum_even([1,2,3,4])==6\nassert sum_even([])==0"),
    ("Write is_prime(n): return True or False.",
     "assert not is_prime(1)\nassert is_prime(2)\nassert not is_prime(9)"),
    ("Write reverse_words(s): reverse the word order, with single spaces.",
     "assert reverse_words('  hi   there ')=='there hi'"),
    ("Write second_largest(nums): the second largest distinct value, or None.",
     "assert second_largest([3,1,3,2])==2\nassert second_largest([5,5]) is None"),
    ("Write caesar(s, k): shift letters by k, wrapping around, keeping case and other characters.",
     "assert caesar('Zebra, z!', 1)=='Afcsb, a!'\nassert caesar('a', -1)=='z'"),
    ("Write compress(s): run-length encode, omitting the count when it is 1.",
     "assert compress('aaabccd')=='a3bc2d'\nassert compress('')==''"),
    ("Write balanced(s): True if (), [] and {} are properly nested, ignoring other characters.",
     "assert balanced('a(b[c]{d})')\nassert not balanced('([)]')\nassert not balanced('(')"),
    ("Write next_palindrome(n): the smallest palindrome strictly greater than n.",
     "assert next_palindrome(9)==11\nassert next_palindrome(121)==131"),
]

UNSEEN = [
    ("Write max_value(nums): the largest number, or None if empty.",
     "assert max_value([-5,-2,-9])==-2\nassert max_value([]) is None"),
    ("Write count_words(s): the number of words.",
     "assert count_words('a  b c ')==3\nassert count_words('')==0"),
    ("Write factorial(n) for n >= 0.",
     "assert factorial(0)==1\nassert factorial(5)==120"),
]