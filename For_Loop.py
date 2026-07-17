# CODE 1 :-
#  IN NEXT LINE
# string = "hello"
# # in => membership operator
# for var in string:
#     print(var)
#  IN SINGLE LINE
# string = "hello"
# for var in string:
#     print(var, end="")  # end="" prevents a new line after each print


#  CODE 2 :- TO CHECK WORD EXISTS IN STRING OR NOT
# string = "Hello"
# # conditional statement
# if 'o' in string:
#     print("o exists in string..")


# CODE 3 :- USE FOR LOOP ON SEQUENCE (1,2,3,....) RANGE
# n = int(input("Enter the num: "))
# for i in range(n):
#     print(i)


# QUESTION :- TO COUNT THE NUMBER OF i's IN "artificial intelligence".
# word = "artificial intelligence"
# count = 0
# for ch in word:
#     if(ch == 'i'):
#         count += 1
# print("count of i = ",count)


# QUESTION :- COUNT THE VOWEL
# VOWEL :- a,e,i,o,u
# word = "artificial"
# count = 0
# for ch in word:
#     if(ch=='a' or ch=='e' or ch=='i' or ch=='o' or ch=='u'):
#         count+=1
# print("ans = ",count)


#  RANGE () FUNCTION
# print("for i")
# for i in range(5):
#     print(i)
# print("for j")
# for j in range(1,6):
#     print(j)
# print("for k")
# for k in range(1,10,2):
#     print(k)


sum = 0
for i in range(1,6):
    sum += i
print(sum)