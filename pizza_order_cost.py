pizza_size = input("Enter pizza size (small or large):").lower()
num_toppings = int(input("Enter the number of toppings: "))
delivery_distance = float(input("Enter the delivery dictance in miles: "))
if pizza_size == "small":
    base_cost = 8
elif pizza_size == "large":
    base_cost = 12
else:
    print("Invalid pizza size entered. Defaulting base cost to $0.")
    base_cost = 0
print(f"Base cost is: ${base_cost}")
toppings_cost = num_toppings * 1
if delivery_distance ==0:
    delivery_fee = 0
elif delivery_distance <= 5:
    delivery_fee = 2
else:
    extra_mile = delivery_distance - 5
    delivery_fee = 2 + (extra_mile * 1)
total_cost = base_cost + toppings_cost + delivery_fee
print(f"The total cost of your pizza order is: ${total_cost:.2f}")


