from pulp import *

prob = LpProblem("Fábrica de Brinquedos", LpMaximize)
x1 = LpVariable("Carrinhos", 0,None, LpInteger)
x2 = LpVariable("Bonecas", 0, None, LpInteger)

# Função Objetivo
prob += 12*x1 + 10*x2

#Restrições
prob += 3*x1 + 2*x2 <= 60 #Plástico
prob += 2*x1 + 1*x2 <= 40 #Minutos de Montagem
prob += 1*x1 + 1*x2 <= 30 #Pintura
prob.solve()

print("Status da Solução:", LpStatus[prob.status])
print("-" * 30)
print("Plano de Produção Ideal:")
print(f"Quantidade Carrinhos: {x1.varValue}")
print(f"Quantidade Bonecas: {x2.varValue}")
print("-" * 30)
print(f"Lucro: R$ {pulp.value(prob.objective)}")