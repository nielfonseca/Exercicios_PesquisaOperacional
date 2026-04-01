from pulp import *

prob = LpProblem("Dieta para Gado de Corte", LpMinimize)
x1 = LpVariable("Milho", 0,None, LpInteger)
x2 = LpVariable("Farelo de Soja", 0, None, LpInteger)
x3 = LpVariable("Suplemento Mineral", 0, None, LpInteger)

# Função Objetivo
prob += 2*x1 + 5*x2 + 12*x3

#Restrições
prob += 5*x1 + 20*x2 + 10*x3 >= 400 #Proteina
prob += 30*x1 + 10*x2 + 5*x3 >= 600 #Calorias
prob += 1*x1 + 1*x2 + 1*x3 <= 100 #Limite da produção
prob += x3 <= 0.1 * (x1 + x2 + x3) #Toxidade do Suplemento mineral
prob += x1 >= 2 * x2 #Palatabilidade
prob.solve()

print("Status da Solução:", LpStatus[prob.status])
print("-" * 30)
print("Plano de Produção Ideal:")
print(f"Quantidade de Milho: {x1.varValue}")
print(f"Quantidade de Soja: {x2.varValue}")
print(f"Quantidade de Sup. Mineral: {x3.varValue}")
print("-" * 30)
print(f"Lucro: R$ {pulp.value(prob.objective)}")