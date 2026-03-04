#day-9
#using functions
"""
#function definition
def even_or_odd(x):
    if x%2==0:
        return 'even'
    else:
        return 'odd'
#function calling
n=int(input())
res=even_or_odd(n)
print(res)
"""
#same program using print()
""""
def even_or_odd(x):
    if x%2==0:
        print('even')
    else:
        print('odd')
#function calling
n=int(input())
res=even_or_odd(n)
print(res)
"""

"""#sum of list of numbers
def sum_of_list(numbers):
    total=0
    for num in numbers:
        total+=num
    return total

my_list=[2,3,4,5]
result=sum_of_list(my_list)
print(result)"""

"""#sum of two numbers using functions
def sum_two_numbers(a,b):
    sum=a+b
    return sum
n1=int(input())
n2=int(input())
result=sum_two_numbers(n1,n2)
print(result)"""


'''#sum of three numbers using function
def sum_three_numbers(a,b,c):
    return a+b+c
n1=int(input())
n2=int(input())
n3=int(input())
result=sum_three_numbers(n1,n2,n3)
print(result)
'''
#sub of two numbers
def sub(a,b):
    sub=a-b
    return sub
n1=int(input())
n2=int(input())
print(sub(n1,n2))

