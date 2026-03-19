import os 
from datetime import datetime

print("=== SISTEMA DE CONSUMO DE ENERGIA =====")

Cliente = input("Nome do cliente: ")

print("\nTipo de cliente")
print("1 - Residencial")
print("2 - Comercial")
print("3 - Industrial")

tipo = int(input("Escolha o tipo de cliente: "))

if tipo == 1:
    tipo_cliente = "Residencial"
    valor_kwh = 0.85
elif tipo == 2:
    tipo_cliente = "Comercial"
    valor_kwh = 1.10
elif tipo == 3:
    tipo_cliente = "Industrial"
    valor_kwh = 0.65
else:
    print("Tipo Invalido!")
    exit()
    
consumos = []

print("\nDigite os consumos em kwh (0 para finalizar): ")
print("---------------------------")

while True:
    consumo = float(input("Consumo (kwh): "))
    
    if consumo == 0:
        break
    
    consumos.append(consumo)
    
total = sum(consumos)
media = total / len(consumos)
maior = max(consumos)
menor = min(consumos)

if total <= 150:
    classificacao = "Baixo"
elif total <= 300:
    classificacao = "Medio"
else:
    classificacao = "Alto"
    
valor_total = total * valor_kwh

print("\n========RESUMO DO CONSUMO=========")
print(f"Consumo total: {total: .2f} kwh")
print(f"Consumo medio: {media: .2f} kwh")
print(f"Maior consumo: {maior: .2f} kwh")
print(f"menor consumo: {menor: .2f} kwh")
print(f"classificacao: {classificacao:}")
print(f" Valor total: R$ {valor_total: .2f}")

os.makedirs("relatorios", exist_ok=True)

agora = datetime.now()
data_hora = agora.strftime("%d/%m/%y %H: %M")

arquivo = open("relatorios/ relatorios_energia.txt", "a", encoding="utf-8")

arquivo.write("\n=========RELATORIO DE CONSUMO DE ENERGIA========\n")
arquivo.write(f"Data e hora: {data_hora} \n")
arquivo.write(f"cliente: {Cliente} \n")
arquivo.write(f"Tipo de cliente: {tipo_cliente} \n")
arquivo.write(f"Valor do kwh: R$: {valor_kwh} \n")

arquivo.write("Consumos registrados:\n")
for c in consumos:
    arquivo.write(f"{c} kwh\n")
    
arquivo.write(f"\nConsumo Total: {total: .2f} kwh\n")
arquivo.write(f"\nConsumo medio: {media: .2f} kwh\n")
arquivo.write(f"\nMaior consumo: {maior: .2f} kwh\n")
arquivo.write(f"\nMenor consumo: {menor: .2f} kwh\n")
arquivo.write(f"classificacao: {classificacao:}")
arquivo.write(f" Valor total da conta: R$ {valor_total: .2f}")
arquivo.write("-----------------------\n")

arquivo.close()
