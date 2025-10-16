import re

pattern = r'ab*'
test_strings = ['a', 'ab', 'abb', 'ac', 'b', 'aab']
for s in test_strings:
    if re.fullmatch(pattern, s):
        print(s)


import re

pattern = r'ab{2,3}'
test_strings = ['abb', 'abbb', 'a', 'ab', 'abbbb']
for s in test_strings:
    if re.fullmatch(pattern, s):
        print(s)


import re

text = "hello_world test_case Python3 test_Case"
result = re.findall(r'[a-z]+_[a-z]+', text)
print(result)


import re

text = "Hello world This Is A Test"
result = re.findall(r'[A-Z][a-z]+', text)
print(result)


import re

pattern = r'a.*b$'
test_strings = ['a123b', 'ab', 'acb', 'a_b', 'a12c']
for s in test_strings:
    if re.fullmatch(pattern, s):
        print(s)


import re

text = "Hello, world. How are you today"
result = re.sub(r'[ ,.]', ':', text)
print(result)


import re

def snake_to_camel(s):
    parts = s.split('_')
    return parts[0] + ''.join(word.capitalize() for word in parts[1:])

print(snake_to_camel("this_is_a_test"))


import re

text = "SplitAtUpperCaseLetters"
result = re.split(r'(?=[A-Z])', text)
print(result)


import re

text = "InsertSpacesBetweenWordsStartingWithCapitalLetters"
result = re.sub(r'(?=[A-Z])', ' ', text).strip()
print(result)


import re

def camel_to_snake(s):
    return re.sub(r'(?<!^)(?=[A-Z])', '_', s).lower()

print(camel_to_snake("thisIsATestString"))