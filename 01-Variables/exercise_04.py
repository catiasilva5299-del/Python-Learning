car_model = input("Insert the car model: ")
travel_distance = int(input("Enter travel distance (km): "))
average_consumption = float(input("Enter the average fuel consumption (L/100KM): "))
fuel_price = float(input("Enter the fuel price: "))

fuel_required= (average_consumption * travel_distance)/100
total_cost = fuel_required * fuel_price
cost_km = total_cost/travel_distance

print("---Travel Summary---")
print(f"Car model: {car_model}")
print(f"Distance: {travel_distance} KM")
print(f"Average consumption: {average_consumption:.2f} L/100 km")
print (f"Fuel Required: {fuel_required:.2f}L")
print(f"Total travel cost: {total_cost:.2f} EUR")
print(f"Cost per kilometer: {cost_km:.2f} EUR")