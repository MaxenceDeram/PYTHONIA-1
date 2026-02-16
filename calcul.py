# Scores list
scores = [30, 32, 31, 27, 26, 29]

# 1️⃣ Compute the mean
total = 0
count = 0

for score in scores:
    total = total + score
    count = count + 1

mean = total / count

# 2️⃣ Compute the variance
sum_squared_diff = 0

for score in scores:
    difference = score - mean
    squared_difference = difference * difference
    sum_squared_diff = sum_squared_diff + squared_difference

variance = sum_squared_diff / count

# 3️⃣ Compute standard deviation (without math.sqrt)
# We compute square root manually using Newton's method

def square_root(number):
    guess = number
    precision = 0.00001
    
    while True:
        new_guess = (guess + number / guess) / 2
        if abs(new_guess - guess) < precision:
            return new_guess
        guess = new_guess

std_dev = square_root(variance)

# 4️⃣ Prediction
prediction = mean
lower_bound = mean - std_dev
upper_bound = mean + std_dev

# Results
print("Mean:", mean)
print("Variance:", variance)
print("Standard deviation:", std_dev)
print("Predicted next score:", prediction)
print("Likely interval:", lower_bound, "to", upper_bound)
