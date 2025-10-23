#Variant 2: Parking Garage Calculator
print('\n\n=== Parking Garage Calculator ===')
print('Enter day type: weekday, weekend, or holiday')
print('Type "done" when finished entering hours')
total = 0
while True:
    type=input('\nEnter day type for 1 hour: ') 
    if type == 'done':
        break
    if type == 'weekday':
        price = 8
    elif type == 'weekend':
        price = 6
    elif type == 'holiday':
        price = 5
    else:
        print('Invalid type, please enter "weekday", "weekend", "holiday" or "done"')
        continue
    total += price
    print(f"Price: ${price}")
    print(f'Current total:  ${total}') 
    
    
print('\n ==== Parking Summary ===')
print(f'Subtotal: ${total}')
if total >= 50:
    discount = 7
    final_total = total - discount
    print(f'Frequent Parker Discount: -${discount}')
        
else:
    final_total = total
    print(f'Frequent Parker Discount: $0')
print(f"Final Total: ${final_total}")
print('Thank you for parking with us!')
 

