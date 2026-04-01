from pulp import *

prob = LpProblem("Dispositivos Eletrônicos", LpMaximize)
x1 = LpVariable("Tablets", 0,None, LpInteger)
x2 = LpVariable("Smartphones", 0, None, LpInteger)

# Função Objetivo
prob += 100*x1 + 120*x2

#Restrições
prob += 4*x1 + 2*x2 <= 40 #Montagem
prob += 1*x1 + 2*x2 <= 16 #Teste
prob += x2 <= 2*x1 #Diversidade
prob += 1*x1 <= 8 #Limite de Telas
prob += 1*x1 + 1*x2 >= 5 #Frete
prob.solve()

print("Status da Solução:", LpStatus[prob.status])
print("-" * 30)
print("Plano de Produção Ideal:")
print(f"Quantidade de Tablets: {x1.varValue}")
print(f"Quantidade de Smartphones: {x2.varValue}")
print("-" * 30)
print(f"Lucro: R$ {pulp.value(prob.objective)}")