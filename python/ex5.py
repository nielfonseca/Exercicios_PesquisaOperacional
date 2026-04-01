from pulp import *

prob = LpProblem("Lanchonete", LpMaximize)
x1 = LpVariable("Suco de Laranja", 0,None, LpInteger)
x2 = LpVariable("Suco de Melancia", 0, None, LpInteger)

# Função Objetivo
prob += 8*x1 + 6*x2

#Restrições
prob += 10*x1 + 2*x2 <= 100 #Frutas
prob += 5*x1 + 10*x2 <= 120 #Minutos
prob += 1*x1 + 1*x2 <= 20 #Espaço
prob.solve()

print("Status da Solução:", LpStatus[prob.status])
print("-" * 30)
print("Plano de Produção Ideal:")
print(f"Quantidade Suco de Laranja: {x1.varValue}")
print(f"Quantidade Suco de Melancia: {x2.varValue}")
print("-" * 30)
print(f"Lucro: R$ {pulp.value(prob.objective)}")