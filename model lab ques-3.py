from collections import Counter

data = [
    ["Low","Road","Long","Yes"],
    ["High","Air","Short","No"],
    ["Medium","Rail","Medium","No"],
    ["Low","Road","Medium","Yes"]
]

def naive_bayes(new):
    total = len(data)
    class_count = Counter(row[3] for row in data)
    
    probs = {}
    
    for cls in class_count:
        rows = [row for row in data if row[3]==cls]
        prob = class_count[cls]/total
        
        for i in range(3):
            count = sum(1 for row in rows if row[i]==new[i])
            prob *= count/len(rows)
        
        probs[cls] = prob
    
    return probs

new = ["Low","Road","Long"]
result = naive_bayes(new)

print("Probabilities:", result)
print("Prediction:", max(result, key=result.get))
