import math

# Dataset
data = [
    ["Low","Road","Long","Yes"],
    ["High","Air","Short","No"],
    ["Medium","Rail","Medium","No"],
    ["Low","Road","Medium","Yes"]
]

labels = ["SupplierRating","TransportMode","Distance"]

# Entropy function
def entropy(data):
    total = len(data)
    yes = sum(1 for row in data if row[3]=="Yes")
    no = total - yes
    
    if yes==0 or no==0:
        return 0
    
    p1 = yes/total
    p2 = no/total
    return -p1*math.log2(p1) - p2*math.log2(p2)

# Information Gain
def info_gain(data, col):
    total_entropy = entropy(data)
    values = set(row[col] for row in data)
    weighted_entropy = 0
    
    for val in values:
        subset = [row for row in data if row[col]==val]
        weighted_entropy += (len(subset)/len(data)) * entropy(subset)
    
    return total_entropy - weighted_entropy

# Find best attribute
gains = []
for i in range(3):
    gains.append(info_gain(data,i))

best = gains.index(max(gains))

print("Entropy:", entropy(data))
print("Information Gains:", gains)
print("Best Attribute:", labels[best])

# Prediction (simple rule)
def predict(new):
    if new[0]=="Low":
        return "Yes"
    else:
        return "No"

new_shipment = ["Low","Road","Long"]
print("Prediction:", predict(new_shipment))
