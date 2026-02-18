import math

data = [
    ["Low","Road","Long","Yes"],
    ["High","Air","Short","No"],
    ["Medium","Rail","Medium","No"],
    ["Low","Road","Medium","Yes"]
]

encode = {
    "Low":1,"Medium":2,"High":3,
    "Road":1,"Air":2,"Rail":3,
    "Short":1,"Medium":2,"Long":3,
    "Yes":1,"No":0
}

encoded = []
for row in data:
    encoded.append([encode[row[0]],encode[row[1]],encode[row[2]],encode[row[3]]])

new = ["Low","Road","Long"]
new_encoded = [encode[new[0]],encode[new[1]],encode[new[2]]]

distances = []
for row in encoded:
    d = math.sqrt((row[0]-new_encoded[0])**2 +
                  (row[1]-new_encoded[1])**2 +
                  (row[2]-new_encoded[2])**2)
    distances.append((d,row[3]))

distances.sort()

k=3
neighbors = distances[:k]

yes = sum(1 for n in neighbors if n[1]==1)
no = k - yes

print("Prediction:", "Yes" if yes>no else "No")
