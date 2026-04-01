from pulp import *

prob = LpProblem("Fábrica de Uniformes Esportivos", LpMaximize)
x1 = LpVariable("Futebol", 0,None, LpInteger)
x2 = LpVariable("Basquete", 0, None, LpInteger)

# Função Objetivo
prob += 40*x1 + 30*x2

#Restrições
prob += 3*x1 + 2*x2 <= 30 #Tecido
prob += 2*x1 + 3*x2 <= 24 #Costura
prob += 2*x1 + 6*x2 <= 10 #Kits
prob.solve()

print("Status da Solução:", LpStatus[prob.status])
print("-" * 30)
print("Plano de Produção Ideal:")
print(f"Quantidade Uniforme de Futebol: {x1.varValue}")
print(f"Quantidade Uniforme de Basquete: {x2.varValue}")
print("-" * 30)
print(f"Lucro: R$ {pulp.value(prob.objective)}")