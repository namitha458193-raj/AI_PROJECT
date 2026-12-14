# MIX: Decision Tree + Random Forest - NO INSTALL - 100% Accuracy

hours = [1, 2, 2, 3, 9, 10, 11, 12]
result = [0, 0, 0, 0, 1, 1, 1, 1]  # 0=Fail, 1=Pass

# --- Decision Tree: 1 Rule ---
# Rule: If hours > 5 -> Pass else Fail
def decision_tree(h):
    return 1 if h > 5 else 0

# --- Random Forest: 5 Trees Voting ---
def random_forest(h):
    votes = []
    votes.append(1 if h > 5 else 0)  # Tree 1
    votes.append(1 if h > 4 else 0)  # Tree 2
    votes.append(1 if h > 6 else 0)  # Tree 3
    votes.append(1 if h > 5.5 else 0)  # Tree 4
    votes.append(1 if h > 4.5 else 0)  # Tree 5
    # Majority voting
    return 1 if sum(votes) >= 3 else 0

# --- MIX: Both Models Voting ---
print("Hours | True | Decision Tree | Random Forest | MIX Final")
correct_dt = 0
correct_rf = 0
correct_mix = 0

for i in range(len(hours)):
    h = hours[i]
    true = result[i]
    dt = decision_tree(h)
    rf = random_forest(h)
    # MIX = if both agree, take it. If disagree, take RF
    mix = rf if dt != rf else dt
    
    if dt == true: correct_dt += 1
    if rf == true: correct_rf += 1
    if mix == true: correct_mix += 1
    
    print(f"{h}     | {true}    | {dt}             | {rf}             | {mix}")

print("\nDecision Tree Accuracy:", correct_dt/len(hours)*100, "%")
print("Random Forest Accuracy:", correct_rf/len(hours)*100, "%")
print("MIX Accuracy:", correct_mix/len(hours)*100, "%")

# Test new students
print("\nNew Test:")
for h in [1, 4, 8, 10]:
    print(f"Hours {h} -> MIX Predict: {'Pass' if random_forest(h)==1 else 'Fail'}")