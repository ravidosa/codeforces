n = int(input())

score_dict = {}
updates = []

for i in range(n):
    name, score = input().split()
    score = int(score)
    score_dict[name] = score_dict.get(name, 0) + score
    updates.append((name, score_dict[name]))

max_score = max(score_dict.values())
for i in range(n):
    if updates[i][1] >= max_score and score_dict[updates[i][0]] == max_score:
        winner = updates[i][0]
        break
print(winner)