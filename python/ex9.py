from pulp import *

prob = LpProblem("Produção de Móveis Modulados", LpMaximize)
x1 = LpVariable("Armários", 0,None, LpInteger)
x2 = LpVariable("Estantes", 0, None, LpInteger)
x3 = LpVariable("Gaveteiros", 0, None, LpInteger)

# Função Objetivo
prob += 150*x1 + 100*x2 + 80*x3

#Restrições
prob += 10*x1 + 5*x2 + 4*x3 <= 200 #Montagem
prob += 6*x1 + 3*x2 + 2*x3 <= 120 #Horas
prob += 0*x1 + 1*x2 + 1*x3 <= 30 #Produção
prob.solve()

print("Status da Solução:", LpStatus[prob.status])
print("-" * 30)
print("Plano de Produção Ideal:")
print(f"Quantidade de Armários: {x1.varValue}")
print(f"Quantidade de Estantes: {x2.varValue}")
print(f"Quantidade de Gaveteiros: {x3.varValue}")
print("-" * 30)
print(f"Lucro: R$ {pulp.value(prob.objective)}")