import matplotlib.pyplot as plt

cities = ['Delhi', 'Mumbai', 'Kolkata', 'Chennai', 'Bangalore']
population = [19000000, 12500000, 9000000, 8000000, 9500000]

plt.bar(cities, population)
plt.title("Population of 5 Indian Cities")
plt.xlabel("Cities")
plt.ylabel("Population")
plt.show()
