def calculate_average(scores): 
	valid_scores = [] 
for score in scores: 
        if score >= 0 and score <= 100: 
	valid_scores.append(scores) 
total = sum(valid_scores) 
average = total / len(scores) 
  return average 
scores = [75, 82, -5, 91, 110, 68] 
average = calculate_average(scores) 
print("Valid scores:", valid_scores) 
print("Average:", average) 
print("Number of scores:", len(valid_scores)) 
