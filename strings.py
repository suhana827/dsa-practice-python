# To check if one string is a substring of another

# word = "coding is fun"
# sub_string = "code"
# if sub_string in word:
#     print("yes")
# else:
#     print("No")


# Q1. Write a Python program to print the length of the string 
# "hello world" and convert it to uppercase.

# s = "hello world"
# s = s.capitalize()
# print(s,len(s))


# Q2. Declare two strings name = "Suhana" and greet = "Hello"
# and print them together in one line.

# greet = "Hello"
# name = "Suhana"
# print(greet + name)


# Q3. Compare if "apple" and "Apple" are 
# the same string (case-sensitive check).

# a = "apple"
# p = "Apple"
# if a == p:
#     print("same")
# else:
#     print("not similar")

# Q5. Slice "python" to print "yth" only.
# word = "python"
# print(word[1:4])


# Q7. Find the ASCII value of 'A' using a built-in function.
# Q8. Find the character that has ASCII value 100.

# print(ord('A'))
# print(chr(100))


# Q9. Check if the word "code" is 
# in the sentence "coding is fun and code is power".

# main_string = "code"
# second_string = "coding is fun and code is power"
# sub_string = "code"

# if sub_string in main_string and sub_string in second_string:
#     print("yes in both")
# elif sub_string in main_string:
#     print("yes in main_string")
# elif sub_string in second_string:
#     print("yes in second_string")
# else:
#     print("not present in both")



# Q10. Find the first and last occurrence of "is" 
# in "This is his vision".

# word = "This is his vision"

# first = word.find("is")
# last = word.rfind("is")

# print(first," ",last)


# Q11. Count how many times "na" appears in "banana".

# s = "banana"
# print(s.count("na")) 



def get_subsequences(s):
    if s == "":
        return [""]
    rest_subseq = get_subsequences(s[1:])
    return rest_subseq + [s[0] + seq for seq in rest_subseq]

print(get_subsequences("abc"))
