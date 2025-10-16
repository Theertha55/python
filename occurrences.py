def replace_occurrences(s):
    if not s:
        return ""
    first_char = s[0]
    replaced = first_char + s[1:].replace(first_char, '$')
    return replaced
input_string = input("Enter a string: ")
result = replace_occurrences(input_string)
print("Modified string:", result)
