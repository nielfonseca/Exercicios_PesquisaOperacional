from pulp import *

prob = LpProblem("Oficina de Bicicletas", LpMaximize)
x1 = LpVariable("Bicicleta de Montanha", 0,None, LpInteger)
x2 = LpVariable("Bicicleta de Passeio", 0, None, LpInteger)

# Função Objetivo
prob += 80*x1 + 60*x2

#Restrições
prob += 2*x1 + 1*x2 <= 20 #Engrenagem
prob += 3*x1 + 3*x2 <= 45 #Horas
prob += 1*x1 + 1*x2 <= 12 #Espaço
prob.solve()

print("Status da Solução:", LpStatus[prob.status])
print("-" * 30)
print("Plano de Produção Ideal:")
print(f"Quantidade Bicicleta de Montanha: {x1.varValue}")
print(f"Quantidade Bicicleta de Passeio: {x2.varValue}")
print("-" * 30)
print(f"Lucro: R$ {pulp.value(prob.objective)}")