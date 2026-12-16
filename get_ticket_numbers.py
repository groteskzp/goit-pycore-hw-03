import random

def get_ticket_numbers(min_num, max_num, quantity):
    """Function return uniq quanity numbers from min to max"""
       
    numbers = set()
       
    if min_num > 0 and max_num <= 1000 and min_num < max_num and max_num - min_num + 1 > quantity and quantity > 0:
        while len(numbers) < quantity:
          numbers.add(random.randint(min_num, max_num))
        return sorted(numbers)
    else: return []


print(get_ticket_numbers(1,36,6))