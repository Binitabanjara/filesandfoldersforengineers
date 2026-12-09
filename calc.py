#8.Write a Python program to count the even and odd numbers from a given list and also print them
#  separately. 
def count_even_odd(lst):
    even_count = 0
    odd_count = 0
    even_numbers = []
    odd_numbers = []

    for num in lst:
        if num % 2 == 0:
            even_count += 1
            even_numbers.append(num)
        else:
            odd_count += 1
            odd_numbers.append(num)

    print("Even count:", even_count)
    print("Even numbers:", even_numbers)
    print("Odd count:", odd_count)
    print("Odd numbers:", odd_numbers)