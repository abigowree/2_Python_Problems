# Given an array of integers, count how many numbers are even and how many are odd.
numbers=[1,2,3,4,5]
even=0
odd=0
for n in numbers:
    if n%2==0:
        even+=1
    else:    
        odd+=1 
print({"even:",even,"odd:",odd})
# Given an array of integers and a target element, find the indices of its first and last occurrence.
def find_indeies(lst,tar_val):
    fst_index=None
    lst_index=None
    for i in range(len(lst)):
        if lst[i]==tar_val:
            fst_index=i
            break
    for i in range(len(lst)-1,-1,-1):
        if lst[i]==tar_val:
            lst_index=i
            break
    return {'first_index':fst_index,'last_index':lst_index}
print(find_indeies([5, 2, 3, 5, 7, 5, 8],5))
# Given a string, the task is to reverse the order of the words in the given string.
s = "i love programming very much"

word = ""
result = ""

for i in range(len(s)-1, -1, -1):   # go backward
    if s[i] != " ":
        word = s[i] + word
    else:
        result += word + " "
        word = ""
result += word

print(result)

