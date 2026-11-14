"""for i in range(20, 41, 2):
    print(i)

name = "Nirranjan"
for i in name:
    print(i, end="")

#input an integer value
n = int(input("Enter the number whose sum you want to find: "))
sum=0

#Iterates for n+1 times to n+1
for i in range(1, n+1):
    sum = sum+i
print("\nSum =", sum)

#Input a word or sentence
string = input("Please enter your own String : ")

string2 = ('')
#loop for printing in reverse
for i in string:
    string2 = i + string2
print("\nThe Original String = ", string)
print("The Reversed String =", string2)"""

# input number greater than 1
n = int(input("Enter the value of n: "))

# print the numbers from n to 1
print ("numbers from {0} to {1} are: ".format(n,1))

# loop to print numbers
for i in range(n,-3,-1):
    print (i)