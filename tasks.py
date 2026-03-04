# Exercise 1
# Dataset:
texts = ["cat", "dog", "bird", "fish123"]

# Regex:
pattern = r"[a-z]"

# What do you think this regex does?
# Which of the texts will match?


# Exercise 2
# Dataset:
texts = ["cat", "dog", "bird", "fish123"]

# Regex:
pattern = r"[a-z]+"

# What is the difference between [a-z] and [a-z]+?
# Do you think the result will change?


# Exercise 3
# Dataset:
texts = ["cat", "dog", "bird", "fish123"]

# Regex:
pattern = r"^[a-z]+$"

# Now the regex includes ^ and $.
# What do these symbols mean?
# Which of the words will match now?


# Exercise 4
# Dataset:
texts = ["hello world", "hello\tworld", "helloworld"]

# Regex:
pattern = r"\s"

# \s means whitespace.
# Which of these rows contain whitespace?


# Exercise 5
# Dataset:
texts = ["hello123", "hello", "123"]

# Regex:
pattern = r"\d"

# \d means digit.
# Which of these contain numbers?


# Exercise 6
# Dataset:
texts = ["hello123", "hello", "123"]

# Regex:
pattern = r"\D"

# \D means "not a digit".
# Which of the rows contain at least one non-digit character?


# Exercise 7
# Dataset:
texts = ["Anna", "Åsa", "Björn", "Olof"]

# Regex:
pattern = r"^[a-z]+$"

# This regex attempts to match only letters a-z.
# Which names do you think will match?
# Why do some disappear?


# Exercise 8
# Dataset:
texts = ["Anna123", "Anna_123", "Anna"]

# Regex:
pattern = r"\w"

# \w means word character.
# What counts as a word character here?


# Exercise 9
# Dataset:
texts = ["apple", "banana", "cherry"]

# Regex:
pattern = r"^a"

# ^ means start of the string.
# Which word starts with the correct letter?


# Exercise 10
# Dataset:
texts = ["apple", "banana", "cherry"]

# Regex:
pattern = r"a$"

# $ means end of the string.
# Which word ends with the correct letter?