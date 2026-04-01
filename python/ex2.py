from pulp import *

prob = LpProblem("Marcenaria", LpMaximize)
x1 = LpVariable("Mesas", 0,None, LpInteger)
x2 = LpVariable("Cadeiras", 0, None, LpInteger)

# Função Objetivo
prob += 50*x1 + 30*x2

#Restrições
prob += 5*x1 + 2*x2 <= 100 #Madeira
prob += 4*x1 + 2*x2 <= 60 #Mão de Obra
prob += 1*x1 + 1*x2 <= 25 #Verniz
prob.solve()

print("Status da Solução:", LpStatus[prob.status])
print("-" * 30)
print("Plano de Produção Ideal:")
print(f"Quantidade Mesas: {x1.varValue}")
print(f"Quantidade Cadeiras: {x2.varValue}")
print("-" * 30)
print(f"Lucro: R$ {pulp.value(prob.objective)}")