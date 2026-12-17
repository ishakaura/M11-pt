
import numpy as np
import matplotlib.pyplot as plt

# Generate population
population = np.random.randint(1, 100, 10000)

# Calculate sample means
means = []

for i in range(1000):
    sample = np.random.choice(population, 30)
    means.append(np.mean(sample))

print("Population Mean:", np.mean(population))
print("Sample Mean:", np.mean(means))

# Plot histogram
plt.hist(means, bins=30, color="skyblue", edgecolor="black")
plt.title("Central Limit Theorem")
plt.xlabel("Sample Mean")
plt.ylabel("Frequency")
plt.show()
