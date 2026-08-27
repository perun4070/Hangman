name = input()

characters = ["é", "ë", "á", "å", "œ", "æ"]
replacements = ["e", "e", "a", "aa", "oe", "ae"]
map_char_to_rep = {"é": "e", "ë": "e", "á": "a", "å": "aa", "œ": "oe", "æ": "ae"}

def normalize(passed_name):
    counter = 0
    # put your code here
    passed_name = list(passed_name)
    for elem in passed_name:
        if elem in characters:
            passed_name[counter] = map_char_to_rep[elem]
        counter += 1
    passed_name = ''.join(passed_name)
    return passed_name

print(normalize(name))