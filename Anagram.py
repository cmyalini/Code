word_list = [
    "listen", "silent", "enlist", "tinsel", "inlets",
    "rat", "tar", "art",
    "evil", "vile", "veil", "live",
    "angel", "glean",
    "dusty", "study",
    "night", "thing",
    "brag", "grab",
    "bored", "robed",
    "save", "vase",
    "heart", "earth"]
word = input("Enter a word: ").lower()
sorted_word = ''.join(sorted(word))
anagrams = [w for w in word_list if ''.join(sorted(w)) == sorted_word and w != word]
if anagrams:
    print("Anagrams found:")
    for a in sorted(anagrams):
        print(a)
else:
    print("No anagram")

