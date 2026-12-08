str_1 = input("Enter the first string: ")
str_2 = input("Enter the second string: ")

strx_1 = ''.join(sorted(list(str_1.replace(' ', '').upper())))
strx_2 = ''.join(sorted(list(str_2.replace(' ', '').upper())))

if len(strx_1) > 0 and strx_1 == strx_2:
    print("Anagram")
else:
    print("Anagram değil...")
