from pulp import *

prob = LpProblem("Fábrica de Tintas", LpMaximize)
x1 = LpVariable("Fachadas", 0,None, LpInteger)
x2 = LpVariable("Interiores", 0, None, LpInteger)

# Função Objetivo
prob += 10*x1 + 8*x2

#Restrições
prob += 6*x1 + 4*x2 <= 24 #Pigmento
prob += 1*x1 + 2*x2 <= 6 #Solvente
prob += 1*x1 + 2*x2 <= 5 #Galões
prob.solve()

print("Status da Solução:", LpStatus[prob.status])
print("-" * 30)
print("Plano de Produção Ideal:")
print(f"Quantidade Tinta de Fachadas: {x1.varValue}")
print(f"Quantidade Tinta de Interiores: {x2.varValue}")
print("-" * 30)
print(f"Lucro: R$ {pulp.value(prob.objective)}")