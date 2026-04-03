import os
from time import sleep


lista = []
vermelho = "\033[31m"
verde = "\033[32m"
amarelo = "\033[33m"
reset = "\033[m" 
while True:
    os.system("clear" if os.name != "nt" else "cls")
    print("-=-" * 10)
    print("MERCADINHO VIRTUAL".center(30))
    print("-=-" * 10)
    print("1 - Adicionar item")
    print("2 - listar itens")
    print("3 - editar item")
    print("4 - editar valor")
    print("5 - remover item")
    print("6 - sair")
    print("=" * 30)
    print(f"{len(lista)} itens adicionados")
    print("=" * 30)
    while True:
        try:
            escolha = int(input("Digite opção: "))
            if escolha not in [1,2,3,4,5,6]:
                print(f"{vermelho}OPÇÃO INEXISTENTE!{reset}")
                sleep(2)
                continue
        except ValueError:
            print(f"{vermelho}DIGITE APENAS NÚMEROS!{reset}")
            sleep(2)
            continue
        break
    
    if escolha == 1:
        
        while True:
            objeto = {}
            item = input("Digite o nome do item: ").title().replace(" De ", " de ").replace(" Da ", " da ").replace(" Do ", " do ").strip()
            if not item.replace(" ", "").isalpha() or item == "":
                print(f"{amarelo}O item deve conter apenas letras!{reset}")
                sleep(2)
                continue
            break         
        objeto["item"] = item
        print(f"{verde}O item \"{item}\" foi criado!{reset}") 
        while True:
            try:    
                preço = float(input(f"Digite quanto custa {"a" if item[0].lower() == "a" else "o"} {item}: "))
                if preço <= 0:
                    print(f"{amarelo}O item não pode custar menos ou 0 reais!{reset}")
                    sleep(2)
                    continue
            except ValueError:
                print(f"{vermelho}DIGITE APENAS NÚMEROS!{reset}")
                sleep(2)
                continue
            break
        objeto["preço"] = preço
        lista.append(objeto.copy())
        print(f"{verde}O preço do {item} foi definido como R${preço:.2f}!{reset}".replace(".", ","))
        sleep(2)
    if escolha == 2:
        if len(lista) == 0:
            print(f"{amarelo}Você não adicionou nenhum item!{reset}")
            sleep(2)
            continue
        else:
            print(f"{"ITENS":=^35}")
            for i, v in enumerate(lista):
                preço_formatado = f"{v["preço"]:.2f}".replace(".", ",")
                print(f"{i + 1}° - {v["item"]:<20}{verde}R${preço_formatado}{reset}")
            print("=" * 35)
            sleep(3)
    if escolha == 3:
        if len(lista) == 0:
            print(f"{amarelo}Você não tem nenhum item para ser editado!{reset}")
            sleep(2)
            continue
        else:
            while True:
                edição = input("Digite o nome do item que você quer editar: ").lower()
                achou = False
                for i in lista:
                    if edição == i["item"].lower():
                        editado = edição.title().replace(" De ", " de ").replace(" Da ", " da ").replace(" Do ", " do ")
                        print(f"{verde}O \"{i["item"]}\" foi editado para \"{editado}\"{reset}")
                        i["item"] = edição.title()
                        achou = True
                        sleep(2)
                        break
                    if not achou:
                        print(f"{amarelo}Esse item não existe!{reset}")
                        sleep(2)
                        continue
                break
                    
    if escolha == 4:
        if len(lista) == 0:
            print(f"{amarelo}Você não tem nenhum item para ser editado!{reset}")
            sleep(2)
            continue
        else:
            while True:
                try:    
                    numeração = int(input("Digite a númeração do produto: "))  
                    if numeração - 1 >= len(lista) or numeração - 1 < 0:
                        print(f"{amarelo}Item não encontrado!{reset}")
                        sleep(2)
                        continue
                    else:
                        while True:  
                            try:    
                                mudança = float(input(f"Digite qual vai ser o novo valor do produto {lista[numeração - 1]["item"]}: R$ "))
                                if mudança <= 0:
                                    print(f"{amarelo}O valor não pode ser menor ou igual a zero!{reset}")  
                                    sleep(2)
                                    continue 
                                else:
                                    lista[numeração - 1]["preço"] = mudança
                                    break
                            except ValueError:
                                print(f"{vermelho}DIGITE APENAS NÚMEROS!{reset}")
                                continue
                        mudança_formatada = f"{mudança:.2f}".replace(".", ",")    
                        print(f"{verde}O valor do {lista[numeração - 1]['item']} foi editado para R${mudança_formatada}!{reset}")
                        sleep(2)
                except ValueError:
                    print(f"{vermelho}Digite apenas números!{reset}")
                    continue
                break
    
    if escolha == 5:
        if len(lista) == 0:
            print(f"{amarelo}Não existe um item para ser excluido!{reset}")
            sleep(2)
            continue
        else:
            while True:
                excluir = input("Digite o nome do item que você quer excluir: ").lower()
                achou = False
                for i in lista:
                    if excluir == i["item"].lower():
                        achou = True
                        break
                if not achou:
                    print(f"{verde}O item \"{excluir.title()}\" não existe.{reset}")
                    sleep(2)
                    continue            
                for i in lista: 
                    if excluir == i["item"].lower():
                        lista.remove(i)
                        excluido = excluir.title()
                        print(f"{verde}O item \"{excluido}\" foi excluido com sucesso!{reset}")
                        achou = True
                        sleep(2)
                        break
                break    

    if escolha == 6:
        while True:    
            descisão = input("Você tem certeza que quer encerrar a plataforma? [S/N] ").upper().strip()
            if descisão not in "SN":
                print(f"{amarelo}Digite apenas entre S (sim) ou N (não)!{reset}")
            break
        if descisão == "S":
            preço_total  = 0
            print(f"{"ITENS":=^35}")
            for i in lista:
                preço_total += i["preço"]
            for i, v in enumerate(lista):
                preço_formatado = f"{v["preço"]:.2f}".replace(".", ",")
                print(f"{i + 1}° - {v["item"]:<20}{verde}R${preço_formatado}{reset}")
            print("=" * 35)
            print(f"{"TOTAL":<25}{verde}R${preço_total:.2f}{reset}")
            while True:
                escolha = input("Você deseja salvar a lista em um arquivo de texto? [S/N] ").upper().strip( )
                if escolha not in "SN":
                    print(f"{amarelo}Digite apenas entre S (sim) ou N (não){reset}")
                    sleep(2)
                    continue
                break
            if escolha == "S":
                with open("lista_de_mercado.txt", "w", encoding="utf-8") as arquivo:
                    arquivo.write(f"{"ITENS":=^35}\n")
                    for i, v in enumerate(lista):
                        preço_formatado = f"{v["preço"]:.2f}".replace(".", ",")
                        arquivo.write(f"{i + 1}° - {v["item"]:<20}R${preço_formatado}\n")
                    arquivo.write(f"{"=" * 35}\n")
                    print("=" * 35)
                    arquivo.write(f"- {"TOTAL":<23}R${preço_total:.2f}\n")
                    arquivo.write(f"{"=" * 35}")
                print("=" * 35)
                print(f"{verde}Lista Salva com Sucesso!{reset}")
                print(f"{verde}👋Até mais!{reset}")
                break
            
            
            
