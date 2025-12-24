num_purchased = int(input('Enter how total number of items have been purchased : '))
price_list = list()

for i in range(1,num_purchased+1):
    items_price = float(input(f'Enter price of item {i} : '))
    price_list.append(items_price)
print(f'total price = {sum(price_list)}')