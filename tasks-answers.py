# Exercise 1
# Dataset:
texts = ["cat", "dog", "bird", "fish123"]

# Regex:
pattern = r"[a-z]"

# Answer:
# Matches any lowercase letter.
# str.contains() would return True if the string contains at least one a-z letter.
# Matching rows:
# cat
# dog
# bird
# fish123


# Exercise 2
# Dataset:
texts = ["cat", "dog", "bird", "fish123"]

# Regex:
pattern = r"[a-z]+"

# Answer:
# + means "one or more".
# It matches sequences of letters instead of just a single letter.
# However, with str.contains() the result is the same as Exercise 1,
# because the regex only needs one match somewhere in the string.
# Matching rows:
# cat
# dog
# bird
# fish123


# Exercise 3
# Dataset:
texts = ["cat", "dog", "bird", "fish123"]

# Regex:
pattern = r"^[a-z]+$"

# Answer:
# ^ = start of string
# $ = end of string
# + = one or more letters
# The entire string must contain only lowercase letters.
# Matching rows:
# cat
# dog
# bird
# Removed:
# fish123 (contains numbers)


# Exercise 4
# Dataset:
texts = ["hello world", "hello\tworld", "helloworld"]

# Regex:
pattern = r"\s"

# Answer:
# \s matches whitespace (space, tab, newline).
# Matching rows:
# hello world
# hello\tworld
# Not matching:
# helloworld


# Exercise 5
# Dataset:
texts = ["hello123", "hello", "123"]

# Regex:
pattern = r"\d"

# Answer:
# \d matches any digit.
# Matching rows:
# hello123
# 123
# Not matching:
# hello


# Exercise 6
# Dataset:
texts = ["hello123", "hello", "123"]

# Regex:
pattern = r"\D"

# Answer:
# \D matches any character that is NOT a digit.
# Matching rows:
# hello123
# hello
# Not matching:
# 123


# Exercise 7
# Dataset:
texts = ["Anna", "Åsa", "Björn", "Olof"]

# Regex:
pattern = r"^[a-z]+$"

# Answer:
# [a-z] means ASCII letters only.
# With case=False, uppercase ASCII letters also match.
# Matching rows:
# Anna
# Olof
# Removed:
# Åsa
# Björn
# Because å, ö are not part of ASCII a-z.


# Exercise 8
# Dataset:
texts = ["Anna123", "Anna_123", "Anna"]

# Regex:
pattern = r"\w"

# Answer:
# \w matches "word characters":
# letters, digits, and underscore.
# Matching rows:
# Anna123
# Anna_123
# Anna
# All rows match because they all contain word characters.


# Exercise 9
# Dataset:
texts = ["apple", "banana", "cherry"]

# Regex:
pattern = r"^a"

# Answer:
# ^ means start of the string.
# Matches strings starting with "a".
# Matching rows:
# apple


# Exercise 10
# Dataset:
texts = ["apple", "banana", "cherry"]

# Regex:
pattern = r"a$"

# Answer:
# $ means end of the string.
# Matches strings ending with "a".
# Matching rows:
# banana