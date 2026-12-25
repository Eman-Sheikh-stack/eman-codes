# Weather Data Analyzer
import random
weather_data = {}
print("Welcome to the Weather Data Analyzer!")
for day in range(1, 8):
    temp = float(input(f"Enter the temperature for day {day}: "))
    weather_data[f"Day {day}"] = temp
print("\n" + "=" * 30)
print(" Your weekly weather report is ready! ")
print("=" * 30 + "\n")
for day, temp in weather_data.items():
    print(f"{day}: {temp}°C")
average_temperature = sum(weather_data.values()) / len(weather_data)
print(f"\nAverage Temperature for the week: {average_temperature:.2f}°C")
highest_temperature = max(weather_data.values())
lowest_temperature = min(weather_data.values())
hottest_day = max(weather_data, key=weather_data.get)
coldest_day = min(weather_data, key=weather_data.get)
print(f"Hottest Day: {hottest_day} with {highest_temperature}°C")
print(f"Coldest Day: {coldest_day} with {lowest_temperature}°C")
if average_temperature > 30:
    print("Praying for your sunscreen at this point😣.")
elif average_temperature < 30 and average_temperature >16:
    print("Weather is lowkey perfect for a walk.\nEnjoy!✨")
elif average_temperature < 16 and average_temperature > 10:
    print("Weather is a bit chilly, Wear a jacket!👺")
else:
    print("Don't get out of bed, Not like you were planning to anyway😶")
reactions = [
    "Wow, that's a hot week! Stay hydrated!💦",
    "Weather is weathering 😩",
    "Cold weather, zero motivation😵",
    "It's freezing! Stay warm and cozy!❄️",
    "stay delulu, not dehydrated😎",
]
print(random.choice(reactions))
