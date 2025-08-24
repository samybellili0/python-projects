import time,random

OPERATORS = ["+","-","*"]
Min_Operand = 3
Max_Operand = 12
total_problems = 10
score = 0

def generate_problem():
    left = random.randint(Min_Operand,Max_Operand)
    right = random.randint(Min_Operand,Max_Operand)
    operator = random.choice(OPERATORS)
    
    expr = str(left) + " " + operator + " " + str(right)
    answer = eval(expr)
    return expr, answer

input("Press enter to start")
print("Get ready...")
print("------------------------")

start_time = time.time()

for i in range(total_problems):
    expr, answer = generate_problem()
    print(expr)
    user_answer = input()
    if int(user_answer) == answer:
        print("Correct!")
        score += 1
    else:
        print("Incorrect!")

end_time = time.time()
total_time = end_time - start_time

print("------------------------")
print("Time: " ,total_time, " seconds")
print("Score: " + str(score) + "/" + str(total_problems))