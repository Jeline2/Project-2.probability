RB=int(1)
BB=int(6)
WB=int(3)
total=RB+BB+WB
prob_a=WB/total
prob_b=WB/total
prob_a_and_b=prob_a*prob_b
print("Probability that the second ball is white given that the first ball is also White:")
print(round((prob_a_and_b),3))
