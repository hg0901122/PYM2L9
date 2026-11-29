# 1) Take a word input from the user and store it in `a`.
a = input("Enter a Word: ")
# 2) Use a `for` loop to iterate through each character `i` in the word `a`.
for i in a:
# 3) For each character, check if it is equal to 'A':
#    a) If `i == 'A'`, print "A is found".
#    b) Use `break` to stop the loop immediately after finding 'A'.
    if i == "A":
        print("A is found")
        break
# 4) If the current character is not 'A', print "A not found".
#    (This message prints for each character until 'A' is found or the loop ends.)
    else:
        print("A not found")