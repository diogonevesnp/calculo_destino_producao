# Função de validação
def ler_numero(mensagem):
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("❌ Erro: Entrada inválida. Digite apenas números inteiros.")

# Função para realização dos cálculos de divisão para cada tipo de produção, envase/expedição.
def quantidade_correta (opcao_linha, quantidade_producao, peso_bag_sacaria_expedicao):
    if opcao_linha == 1:
        total_bag_sacaria_expedicao = (2000 * quantidade_producao) / peso_bag_sacaria_expedicao
    elif opcao_linha == 2:
        total_bag_sacaria_expedicao = (1000 * quantidade_producao) / peso_bag_sacaria_expedicao
    elif opcao_linha == 3 or opcao_linha == 4:
         total_bag_sacaria_expedicao = (2000 * quantidade_producao) / peso_bag_sacaria_expedicao
    elif opcao_linha == 5:
         total_bag_sacaria_expedicao = (2000 * quantidade_producao) / peso_bag_sacaria_expedicao
    elif opcao_linha == 6:
        total_bag_sacaria_expedicao = (2000 * quantidade_producao) / peso_bag_sacaria_expedicao
    elif opcao_linha == 7:
        total_bag_sacaria_expedicao = (2000 * quantidade_producao) / peso_bag_sacaria_expedicao 
    elif opcao_linha == 8:
        total_bag_sacaria_expedicao = (1000 * quantidade_producao) / peso_bag_sacaria_expedicao
    elif opcao_linha == 9:
        total_bag_sacaria_expedicao = (1000 * quantidade_producao) / peso_bag_sacaria_expedicao
    elif opcao_linha == 10:
        total_bag_sacaria_expedicao = (quantidade_producao / peso_bag_sacaria_expedicao) - 10                           
    else:
        total_bag_sacaria_expedicao = 0
    return total_bag_sacaria_expedicao  

# Formatador de valores, padrão brasileiro
def formata_br(valor, casas_decimais=2, dividir_por_mil=False):
    if dividir_por_mil:
        valor = valor / 1000
    formato = f"{valor:,.{casas_decimais}f}"
    formato = formato.replace(",", "X").replace(".", ",").replace("X", ".")
    return formato

# Menu de opções
print ('-' * 40)
print('∷ MENU QUANTIDADE CORRETA POR DESTINO:')
print ('-' * 40)
print('[1] Bag Ruminantes')
print('[2] Bag Pet/Peixes')
print('[3] Sac Ruminantes')
print('[4] Sac Aves/Suínos')
print('[5] Sac Pet/Peixes')
print('[6] Exp Granel Ruminantes')
print('[7] Exp Granel Aves/Suínos')
print('[8] Exp Granel Pet/Peixes')
print('[9] Envase Cães')
print('[10] Carregamento Expedição')
print ('-' * 40)


# Loop para tratamento de erros adicionado
while True:
    opcao_linha = ler_numero ('Digite uma opção de 1 a 10: ')
    if 1 <= opcao_linha <= 10:
        break
    else:
         print("❌ Opção inválida. Escolha entre 1 e 10.")

quantidade_producao = 0
peso_bag_sacaria_expedicao = 1

# Condição de escolha e filtro
if opcao_linha in (1, 2):
    quantidade_producao = ler_numero ('Quantas Bateladas?: ')
    peso_bag_sacaria_expedicao = ler_numero ('Qual o peso de cada bag?: ')
elif opcao_linha in (3, 4):
    quantidade_producao = ler_numero ('Quantas bateladas?: ')
    peso_bag_sacaria_expedicao = ler_numero ('Qual o peso de cada sacaria?: ')
elif opcao_linha == 5:    
  quantidade_producao = ler_numero ('Quantas bateladas?: ')
  peso_bag_sacaria_expedicao = ler_numero ('Qual o peso de cada sacaria?: ')
elif opcao_linha == 6:
  quantidade_producao = ler_numero ('Quantas bateladas?: ')
  peso_bag_sacaria_expedicao = 1
elif opcao_linha == 7:
  quantidade_producao = ler_numero ('Quantas bateladas?: ')
elif opcao_linha == 8:  
  quantidade_producao = ler_numero ('Quantas bateladas?: ')
elif opcao_linha == 9:
  quantidade_producao = ler_numero ('Quantas bateladas?: ')
  peso_bag_sacaria_expedicao = ler_numero ('Qual o peso de cada pacote?: ')
elif opcao_linha == 10:
  quantidade_producao = ler_numero ('Quantidade a ser carregada?: ')
  peso_bag_sacaria_expedicao = ler_numero ('Quantas caixas?: ')  
else:
    print('Opção inválida')  


try:
    # Armazenamento do resultado da função
    resultado = quantidade_correta (opcao_linha, quantidade_producao, peso_bag_sacaria_expedicao)

    # Mostrando o resultado para o usuário
    if opcao_linha == 1:
      print(f'Em uma produção de {quantidade_producao} bateladas na linha de Ruminantes, o total a ser retirado do silo 80701 é de {formata_br(resultado)} Bags')
    elif opcao_linha == 2:
      print(f'Em uma produção de {quantidade_producao} bateladas na linha Pet/Peixes, o total de Big Bag no silo 90907 é de {formata_br(resultado)}')
    elif opcao_linha == 3:
      print(f'Em uma produção de {quantidade_producao} bateladas na linha Ruminantes, o total de Sacarias a ser tirado é de {formata_br(resultado)}')
    elif opcao_linha == 4:
      print(f'Em uma produção de {quantidade_producao} bateladas na linha Aves/Suínos, o total de Sacarias a ser tirado é de {formata_br(resultado)}')
    elif opcao_linha == 5:
      print(f'Em produção de {quantidade_producao} bateladas na linha Pet/Peixes, o total de Sacarias a ser tirado é de {formata_br(resultado)}') 
    elif opcao_linha == 6:
      print(f'Em uma produção de {quantidade_producao} bateladas na linha Ruminantes, o total para o Granel Ruminantes é de {formata_br(resultado)}')
    elif opcao_linha == 7:
      print(f'Em uma produção de {quantidade_producao} bateladas na linha Aves/Suínos, o total para o Granel Aves/Suínos é de {formata_br(resultado)}')  
    elif opcao_linha == 8:
      print(f'Em uma produção de {quantidade_producao} bateladas na linha Pet/Peixes, o total para o Granel Pet/Peixes é de {formata_br(resultado)}')
    elif opcao_linha == 9:
      print(f'Em uma produção de {quantidade_producao} bateladas na linha Pet/Peixes (ração de cães), o total de Pacotes a ser tirado é de {formata_br(resultado)}')
    elif opcao_linha == 10:
      print(f'O caminhão deve ser carregado desta forma, {formata_br(resultado)} em cada caixa.')                            
    else:
      print('Batelada não reconhecida')
except Exception as e:
  print(f"\n❌ Ocorreu um erro inesperado durante o cálculo: {e}")
print() 