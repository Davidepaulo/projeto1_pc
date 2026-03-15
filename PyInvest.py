import math
import random
import datetime
import statistics
import locale

locale.setlocale(locale.LC_ALL, 'Portuguese_Brazil.1252')
#ENTRADAS 
capital = float(input('capital inicial:'))
aporte = float(input('aporte mensal:'))
meses = int(input('prazo do investimento (meses): '))
cdi_anual = float(input('percentual do cdi - cdb (%): '))/100
perc_cdb = float(input('percentual do cdi - lci  (%):'))/100
porc_lci = float(input('rentabilidade do lci (%): '))/100
taxa_fii = float(input('rentabilidade mensal esperada do fii (%): ')) / 100
meta = float(input('meta financeira (R$): '))

#conversao cdi
cdi_mensal = math.pow((1+cdi_anual), 1/12) - 1
#total investido
total_investido = capital + (aporte * meses)

#cdb
taxa_cdb = cdi_mensal * perc_cdb
montante_cdb = (capital * math.pow((1+taxa_cdb),meses))+(aporte * meses)
lucro_cdb_liquido = montante_cdb - total_investido
lucro_cdb = montante_cdb - total_investido
montante_cdb_liquido = total_investido + (lucro_cdb * 0.85)

#lci/lci
taxa_lci = cdi_mensal * porc_lci
montante_lci = (capital * math.pow((1+taxa_lci),meses))+(aporte * meses)

#poupança
taxa_poupanca = 0.005
montante_poupanca = (capital * math.pow((1+taxa_poupanca),meses))+(aporte*meses)

#fii
resultado_fii = []
for i in range(5):
 montante = (capital * math.pow(1+taxa_fii,meses))
 variaçao = random.uniform(-0.03,0.03)  
 montante = montante*(1+variaçao)
 resultado_fii.append(montante)

 media_fii = statistics.mean(resultado_fii)
 mediana_fii = statistics.median(resultado_fii)
desvio_fii = statistics.pstdev(resultado_fii)

#datas 
data_simulacao = datetime.datetime.now()
dias_investimento = meses * 30
data_resgate = data_simulacao + datetime.timedelta(days=dias_investimento)

#meta financeira
meta_atingida = media_fii >= meta

#relatorio final
print("PyInvest - Simulador de Investimentos")
print("--------------------------------------")
print("Data da simulacao:", data_simulacao)
print("Data estimada de resgate:", data_resgate)
print("Total investido:", total_investido)
print("\nRESULTADOS FINANCEIROS")
print("CDB:", locale.currency(montante_cdb_liquido, grouping=True))
print("LCI/LCA:", locale.currency(montante_lci, grouping=True))
print("Poupanca:", locale.currency(montante_poupanca, grouping=True))
print("FII (media):", locale.currency(media_fii, grouping=True))
print("Mediana:", mediana_fii)
print("Desvio padrao:", desvio_fii)
print("Meta atingida:", meta_atingida)
print("\n--- GRAFICO DE INVESTIMENTOS ---")
print("(cada bloco = R$1000)")
blocos_cdb = int(montante_cdb_liquido / 1000)
blocos_lci = int(montante_lci / 1000)
blocos_poupanca = int(montante_poupanca / 1000)
blocos_fii = int(media_fii / 1000)
print("CDB:", "#" * blocos_cdb)
print("LCI/LCA:", "#" * blocos_lci)
print("Poupanca:", "#" * blocos_poupanca)
print("FII:", "#" * blocos_fii)