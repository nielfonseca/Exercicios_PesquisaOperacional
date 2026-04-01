#Daniel Rodrigues - 2023121818
#João Otávio - 2023122142
#Lucas Rodegheri - 2023121758

from pulp import *

prob = LpProblem("Confeitaria", LpMaximize)
x1 = LpVariable("Bolo de Chocolate", 0,None, LpInteger)
x2 = LpVariable("Bolo de Baunilha", 0, None, LpInteger)

# Função Objetivo
prob += 20*x1 + 15*x2

# Restrições
prob += 2 * x1 + 1 * x2 <= 20 #Farinha
prob += 3 * x1 + 3 * x2 <= 36 #Ovos
prob += 1 * x1 + 2 * x2 <= 16 #Tempo
prob.solve()
print("Status da Solução:", LpStatus[prob.status])
print("-" * 30)
print("Plano de Produção Ideal:")
print(f"Quantidade bolo de Chocolate: {x1.varValue}")
print(f"Quantidade bolo de Baunilha: {x2.varValue}")
print("-" * 30)
print(f"Lucro: R$ {pulp.value(prob.objective)}")