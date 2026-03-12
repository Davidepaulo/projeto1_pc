import math
import random
import datetime
import statistics
import locale

locale.setlocale(locale.LC_ALL, ' pt_BR>UTF-8')
#ENTRADAS 
capital = float(input('capital inicial:'))
aporte = float(input('aporte mensal:'))
meses = float(input('cdi anual %:'))/100
cdi_anual = float(input('percentual do cdi - cdb (%): '))
perc_cdb = float(input('percentual do cdi - lci  (%):'))/100
porc_lci = float(input('rentabilidade do fit (%): '))/100
taxa_fii = float(input('meta financeira (R$):')) 
meta     +float(input('meta financeira (R$): '))

#conversao cdi
cdi_mensal = math.pow((1+cdi_anual), 1/12) - 1
#total investido
total_investido = capital + (aporte * meses)

#cdb
taxa_cdb = cdi_mensal * perc_cdb
montante_cdb = (capital * math.pow((1+taxa_cdb),meses))+(aporte * meses)
lucro_cdb_liquido = montante_cdb - total_investido
montante_cdb_liquida =total_investido + (lucro_cdb * 0.85)

#lci/lci
taxa_lci = cdi_mensal * perc_lci
montante_lci = (capital * math.pow((1+taxa_lci),meses))+(aporte * meses)

#poupança
taxa_poupanca = 0.005
montante_poupanca = (capital * math.pow((1+taxa_poupanca),meses))+(aporte*meses)
