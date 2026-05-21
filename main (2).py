alunos = []#CRIA UMA LISTA CHAMADA ALUNOS

#FUNÇÃO PARA MEDIA 
def situacao_individual (a):
   if a >= 7:#SE A NOTA FOR MAIOR OU IGUAL A 7 RETORNA COMO APROVADO
        return "aprovado"
   elif a >= 5 and a < 7:#SE A NOTA FOR MAIOR OU IGUAL A 5 E MENOR QUE SETE RETORNA COMO RECUPERAÇÃO
        return "recuperação"
   else:#SE FOR MENOR QUE 5 RETORNA COMO REPROVADO
        return "reprovado"
       

#ESTETICA
print ("==========================================\n BEM VINDO AO\n SISTEMA DE NOTAS\n ==========================================")
print () 

#SOLICITA OS DADOS (NOME, IDADE, NOTA)
while True:#CRIA UM LOPING INFINITO USANDO True (True = VERDADEIRO)


    lista = {}#CRIA UM DICIONARIO CHAMADO LISTA

    while True:
     escolha = input("Deseja continuar? (S/N): ").strip().upper()

     if escolha == "S" or escolha == "Y":
        print("OK!")
        break
     elif escolha == "N":
        print("Encerrando...")
        print()
        break
     else:
        print("ERRO: Digite apenas S ou N.")
        print()
    if escolha == "N":
        break  

    print ()

    #PEGA O NOME DO ALUNO E PERGUNTA SE QUER AVANÇAR PARA A PROXIMA PARTE DO PROCESSO
    while True:
     nome = (input("Digite o nome do aluno que deseja cadastrar: ")).strip()
     if nome.isalpha():#isalpha VERIFICA SE TEM APENAS LETRAS NA RESPOSTA

        break
     else:
        print("!ERRO: DIGITE APENAS LETRAS!")
        print ()
    

    print ()#ESTETICA

    idade = int(input("Digite a idade do aluno: "))#PEGA A IDADE DO ALUNO 
    while idade <=0:#CASO O USUARIO DIGITE UMA IDADE INVALIDA CRIA UM LOPING REPETINDO A PERGUNTA ATE O USUARIO DIGITAR UMA IDADE VALIDA
        print ("idade invalida")
        idade = int(input("Digite a idade do aluno: "))

    print ()#ESTETICA

    nota = float(input("Digite a nota do aluno: "))#PEGA A NOTA DO ALUNO E CASO DIGITE UMA NOTA INVALIDA INICIA UM LOPING REPETINDO A PERGUNTA ATE UMA RESPOSTA VALIDA SER DADA
    while nota < 0 or nota > 10:
        print ("Digite uma nota entre 0 e 10")
        nota = float(input("Digite a nota do aluno: "))

    print ()#ESTETICA

    situacao = situacao_individual(nota)#USA A FUNÇAO PARA CRIAR O SITUAÇAO DO ALUNO BASEADO NA NOTA

    #ADICIONA OS VALORES NO DICIONARIO
    lista["nome"] = nome
    lista["idade"] = idade
    lista["nota"] = nota
    lista["situacao"] = situacao
    
    # ADICIONA AO DICIONARIO A LISTA PRINCIPAL
    alunos.append(lista)


print ()#ESTETICA

#EXIBINDO OS ALUNOS CADRASTADOS 
print("===============================================================\n NOTAS\n DA SALA\n ===============================================================")
print ()#ESTETICA   

#CRIA VARIAVEIS PARA O ALUNO COM MAIOR E MENOR NOTA (MIN E MAX)
aluno_max = "" 
nota_max = 0
aluno_min = ""
nota_min = 10

#PERCORRE A LISTA PEGANDO OS DADOS
for aluno in alunos:#MOSTRA OS DADOS DOS ALUNOS (NOME, IDADE, NOTA E SITUAÇAO)
    print(f'|Nome: {aluno['nome']}| Idade: {aluno['idade']}| Nota: {aluno['nota']}| Situação: {aluno ['situacao']}|')
    if aluno['nota'] > nota_max:#PERCORRE A LISTA PROUCURANDO A MAIOR NOTA 
        nota_max = aluno['nota']#ADICIONA A MAIOR NOTA A VARIAVEL nota_max
        aluno_max = aluno['nome'] #ADICIONA O NOME DO ALUNO COM A MAIOR NOTA A VARIAVEL aluno_max
    if aluno['nota'] < nota_min:#PERCORRE A LISTA PROUCURANDO A MENOR NOTA 
        nota_min = aluno['nota']#ADICIONA A MENOR NOTA A VARIAVEL nota_min
        aluno_min = aluno['nome']#ADICIONA O NOME COM A MENOR NOTA A LISTA aluno_min


print ()#ESTETICA
#CALCULAR A MEDIA DA TURMA
if len(alunos) > 0:#SE TIVER PELO MENOS UM ALUNO INICIA O PROCESSO
    soma_notas = sum(aluno["nota"] for aluno in alunos)#USA SUM PARA SOMAR TODAS AS NOTAS DO DICIONARIO ALUNO
    media_turma = soma_notas / len(alunos)#USA LEN PARA CONTAR QUANTOS ALUNOS TEM E DIVIDE PELAS AS NOTAS
    print ("===========================DETALHES=====================================")
    print(f"A média da turma é: {media_turma:.2f}")#EXIBE A MEDIA DA TURMA O ":.2" ARREDONDA PARA APENAS DUAS CASAS DECIMAIS
    print(f"A maior nota da turma é: {nota_max:.2f} do aluno {aluno_max}")#EXIBE A MAIOR NOTA JUNTO COM NOME DO ALUNO
    print(f"A menor nota da turma é: {nota_min:.2f} do aluno {aluno_min}")#EXIBE A MENOR NOTA JUNTO COM O NOME DO ALUNO
    print ("========================================================================")

else:#CASO NÃO TENHA NENHUM ALUNO EXIBE A MENSAGEM DE ERRO
    print("Nenhum aluno cadastrado, não há média para calcular.")
