#Solicitar os dados ao usuário
valor_hora = float(input("Digite o valor recebido por hora trabalhada (R$): "))
horas_trabalhadas = float(input("Digite a quantidade de horas trabalhadas no mês: "))

#Calcular o salário bruto
salario_bruto = valor_hora * horas_trabalhadas

#Calcular os descontos
desconto_ir = salario_bruto * 0.11       # 11% de imposto de renda
desconto_inss = salario_bruto * 0.09     # 9% de INSS
desconto_sindicato = salario_bruto * 0.04 # 4% do sindicato

#Calcular o salário líquido
salario_liquido = salario_bruto - (desconto_ir + desconto_inss + desconto_sindicato)

#Exibir os resultados formatados com 2 casas decimais
print("\n--- Demonstrativo de Pagamento ---")
print(f"+ Salário Bruto   : R$ {salario_bruto:.2f}")
print(f"- IR (11%)        : R$ {desconto_ir:.2f}")
print(f"- INSS (9%)       : R$ {desconto_inss:.2f}")
print(f"- Sindicato (4%)  : R$ {desconto_sindicato:.2f}")
print(f"= Salário Líquido : R$ {salario_liquido:.2f}")
