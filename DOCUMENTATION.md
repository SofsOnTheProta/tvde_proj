# PercursoFenomenal - Documentacao detalhada

Este documento explica o projecto passo a passo, como se o leitor estivesse a ver o programa pela primeira vez.

## 1. Objetivo do programa

O programa organiza os trabalhos de uma empresa de TVDE para um periodo de duas horas.

Recebe quatro tipos de informacao:

1. condutores;
2. veiculos;
3. servicos que ja existiam no periodo anterior;
4. reservas para o periodo seguinte.

Com essa informacao, tenta:

- atribuir condutores e veiculos a clientes;
- respeitar o limite diario de cinco horas por condutor;
- verificar a autonomia dos veiculos;
- indicar quando um condutor ou veiculo fica temporariamente indisponivel;
- escrever os dados atualizados de condutores, veiculos e servicos.

Os periodos possiveis sao:

```text
09-11
11-13
13-15
15-17
17-19
19-21
```

Cada periodo representa duas horas do dia.

## 2. Estrutura dos ficheiros Python

O programa principal esta dividido em quatro modulos:

```text
eTVDE.py
getInfo.py
planning.py
outputStatus.py
```

### 2.1 `eTVDE.py`

Este ficheiro coordena todo o processo. Funciona como o chefe da aplicacao.

Ele nao deve calcular todas as regras sozinho. Em vez disso:

- chama funcoes de `getInfo.py` para ler ficheiros;
- chama funcoes de `planning.py` para fazer os calculos;
- chama funcoes de `outputStatus.py` para escrever os resultados.

### 2.2 `getInfo.py`

Este modulo converte ficheiros de texto em estruturas Python.

As estruturas usadas sao principalmente:

- dicionarios para condutores;
- dicionarios para veiculos;
- listas de listas para servicos;
- listas de listas para reservas;
- listas para condutores que esperam por veiculo.

### 2.3 `planning.py`

Este modulo contem as regras do planeamento.

Funciona sobre os dados ja transformados pelo `getInfo.py`.

As suas responsabilidades sao:

- converter horas em minutos;
- calcular o estado de um servico;
- atribuir condutores e veiculos;
- atualizar os condutores;
- atualizar os veiculos.

### 2.4 `outputStatus.py`

Este modulo escreve os resultados em novos ficheiros de texto.

Tambem deve ordenar os dados antes de os escrever:

- condutores por nome;
- veiculos por marca e depois por matricula;
- servicos por hora de fim e depois por matricula.

## 3. Como executar o programa

O programa deve ser executado pelo terminal, estando o terminal dentro da pasta que contem `eTVDE.py`:

```powershell
cd C:\Users\sofia\Documents\GitHub\tvde_proj\eTVDEesqueleto-V2
python eTVDE.py 11-13 colaboradores09-11.txt carros09-11.txt running09-11.txt reservas11-13.txt
```

O primeiro argumento indica o periodo que se pretende calcular.

Os restantes argumentos aparecem exatamente pela seguinte ordem:

```text
periodo
ficheiro dos condutores
ficheiro dos veiculos
ficheiro dos servicos
ficheiro das reservas
```

Exemplo:

```text
11-13                         = periodo seguinte
colaboradores09-11.txt        = condutores do periodo anterior
carros09-11.txt               = veiculos do periodo anterior
running09-11.txt              = servicos do periodo anterior
reservas11-13.txt             = reservas para o novo periodo
```

## 4. Estrutura de um ficheiro de entrada

Os ficheiros seguem uma estrutura semelhante a esta:

```text
Company:
Percurso Fenomenal Lda
Day:
09/11/2026
Period:
09h00 - 11h00
Collaborators:
Alberto Campos, 09h25, 01h50
Carlos Castro, 09h00, 01h45
```

No ficheiro sao importantes:

- a linha `Period`, que indica o periodo existente no cabecalho;
- o texto depois da linha que identifica o tipo de dados;
- o periodo presente no nome do ficheiro.

Exemplo correto:

```text
collaborators09-11.txt
Period:
09h00 - 11h00
```

Exemplo incorreto:

```text
collaborators09-11.txt
Period:
11h00 - 13h00
```

Nesse caso, o programa deve lancar:

```text
File head error: scope inconsistency between name and header in file <nome-do-ficheiro>.
```

## 5. Estrutura dos dados em Python

### 5.1 Condutores

A funcao `readDriversFile` cria um dicionario.

Exemplo:

```python
drivers = {
    "Alberto Campos": ["09h25", "01h50"],
    "Carlos Castro": ["09h00", "01h45"]
}
```

Em cada entrada:

- a chave e o nome do condutor;
- o indice `0` da lista e a hora de chegada;
- o indice `1` da lista e o tempo acumulado nesse dia.

Exemplo:

```python
drivers["Alberto Campos"][0]  # "09h25"
drivers["Alberto Campos"][1]  # "01h50"
```

### 5.2 Veiculos

Depois de `readVehiclesFile`, um veiculo pode ser representado assim:

```python
vehicles = {
    "BB 99 CD": ["byd", "175", "145"]
}
```

Nesta lista:

- indice `0`: marca;
- indice `1`: autonomia total em quilometros;
- indice `2`: quilometros percorridos desde a ultima carga completa.

Exemplo:

```python
vehicles["BB 99 CD"][0]  # "byd"
vehicles["BB 99 CD"][1]  # "175"
vehicles["BB 99 CD"][2]  # "145"
```

### 5.3 Servicos

Um servico e uma lista com oito elementos:

```python
service = [
    "BB 99 CD",
    "Carlos Castro",
    "Chris Cauly",
    "11h00",
    "11h30",
    "baixa",
    "25",
    "charges"
]
```

Os indices sao:

```text
0 - matricula
1 - condutor
2 - cliente
3 - hora de inicio
4 - hora de fim
5 - circuito
6 - quilometros
7 - estado
```

Os estados possiveis sao:

- `continues`: o condutor pode continuar;
- `charges`: o veiculo precisa de carregar;
- `terminates`: o condutor termina nesse dia;
- `standby`: o condutor/veiculo entra ao disponivel ou volta depois da recarga.

### 5.4 Reservas

Uma reserva tem cinco elementos:

```python
reservation = [
    "Conchita Gomez",
    "19h00",
    "19h30",
    "baixa",
    "25"
]
```

Os indices sao:

```text
0 - nome do cliente
1 - hora de inicio
2 - hora de fim
3 - circuito
4 - quilometros
```

## 6. Fluxo completo do programa

O fluxo principal de `eTVDE.py` e:

```text
ficheiros de entrada
        |
        v
getInfo.py: ler condutores
getInfo.py: ler veiculos
getInfo.py: ler servicos
getInfo.py: ler reservas
        |
        v
getInfo.py: organizar condutores disponiveis
getInfo.py: organizar condutores sem veiculo
        |
        v
planning.py: atribuir condutores a reservas
planning.py: criar novos servicos
planning.py: atualizar condutores
planning.py: atualizar veiculos
        |
        v
outputStatus.py: escrever tres ficheiros novos
```

## 7. Explicacao de `eTVDE.py`

### 7.1 Imports

```python
import sys
```

Permite ler os argumentos escritos no terminal.

```python
import getInfo
import planning
import outputStatus
```

Importam os modulos auxiliares para que o programa principal possa usar as suas funcoes.

### 7.2 Funcao `update`

```python
def update(
    nextPeriod,
    driversFileName,
    vehiclesFileName,
    servicesFileName,
    reservationsFileName
):
```

Esta funcao recebe os cinco argumentos necessarios.

`nextPeriod` e uma string como `"11-13"`.

Os restantes argumentos sao nomes de ficheiros.

### 7.3 Leitura dos ficheiros

```python
drivers = getInfo.readDriversFile(driversFileName)
```

Le os condutores do periodo anterior.

```python
vehicles = getInfo.readVehiclesFile(vehiclesFileName)
```

Le os veiculos do periodo anterior.

```python
services = getInfo.readServicesFile(servicesFileName)
```

Le os servicos do periodo anterior.

```python
reservations = getInfo.readReservationsFile(reservationsFileName)
```

Le as reservas que devem ser atendidas no periodo seguinte.

### 7.4 Organizacao das filas

```python
waiting4ServicesList = getInfo.waiting4ServicesList(
    drivers,
    vehicles,
    services
)
```

Cria uma lista com condutores que podem continuar em atividade ou entrar em atividade.

```python
waiting4VehiclesList = getInfo.waiting4VehiclesList(
    waiting4ServicesList,
    drivers
)
```

Cria uma lista com condutores que nao aparecem entre os condutores atualmente ativos.

Cada entrada dessa lista e um tuplo:

```python
(nomeDoCondutor, horaDeChegada)
```

### 7.5 Planeamento

```python
services = planning.updateServices(
    vehicles,
    reservations,
    waiting4ServicesList,
    waiting4VehiclesList
)
```

Ordena as reservas e atribui condutores e veiculos.

O resultado guarda todos os novos servicos no periodo seguinte.

```python
drivers = planning.updateDrivers(services, drivers)
```

Adiciona ao tempo acumulado dos condutores o tempo dos novos servicos.

```python
vehicles = planning.updateVehicles(services, vehicles)
```

Adiciona os quilometros dos novos servicos aos veiculos correspondentes.

### 7.6 Criacao do cabecalho

O programa abre o ficheiro dos condutores apenas para obter o dia:

```python
with open(driversFileName, "r") as inFile:
    allContent = inFile.readlines()

day = allContent[3].strip()
```

Depois cria o cabecalho:

```python
header = (
    "Company:\n"
    "Percurso Fenomenal Lda\n"
    "Day:\n"
    + day
    + "\nPeriod:\n"
    + nextPeriod[:2]
    + "h00 - "
    + nextPeriod[3:]
    + "h00"
)
```

Para `nextPeriod = "11-13"`, o resultado e:

```text
Period:
11h00 - 13h00
```

### 7.7 Substituicao do periodo no nome do ficheiro

```python
def replacePeriod(fileName):
    baseName = fileName.rsplit("\\", 1)[-1].rsplit("/", 1)[-1]
    oldPeriod = baseName.rsplit(".", 1)[0][-5:]
    return baseName.replace(oldPeriod, nextPeriod)
```

Exemplo:

```text
Antes:  collaborators09-11.txt
Depois: collaborators11-13.txt
```

A instrucao:

```python
baseName = fileName.rsplit("\\", 1)[-1].rsplit("/", 1)[-1]
```

funciona nos dois tipos de caminho mais comuns:

- Windows, com `\`;
- caminhos escritos com `/`.

### 7.8 Escrita dos ficheiros finais

```python
outputStatus.writeDriversFile(
    drivers,
    driversOutputName,
    header
)
```

Escreve o ficheiro dos condutores atualizados.

```python
outputStatus.writeVehiclesFile(
    vehicles,
    vehiclesOutputName,
    header
)
```

Escreve o ficheiro dos veiculos atualizados.

```python
outputStatus.writeServicesFile(
    services,
    servicesOutputName,
    header
)
```

Escreve o ficheiro dos servicos planeados.

### 7.9 Execucao pela linha de comandos

```python
if __name__ == "__main__":
```

Esta condicao indica que o codigo seguinte deve ser executado apenas quando o utilizador inicia `eTVDE.py` diretamente.

Se executar:

```powershell
python eTVDE.py 11-13 collaborators09-11.txt cars09-11.txt running09-11.txt reservations11-13.txt
```

`sys.argv` fica parecido com:

```python
[
    "eTVDE.py",
    "11-13",
    "collaborators09-11.txt",
    "cars09-11.txt",
    "running09-11.txt",
    "reservations11-13.txt"
]
```

A lista:

```python
inputArgs[1:6]
```

obtem cinco argumentos, comecando no indice `1` e terminando antes do indice `6`.

O simbolo `*` transforma a lista em argumentos separados:

```python
update(
    "11-13",
    "collaborators09-11.txt",
    "cars09-11.txt",
    "running09-11.txt",
    "reservations11-13.txt"
)
```

## 8. Conversao de horas

As horas sao guardadas como texto:

```text
11h30
```

Antes de se somarem ou subtrairem horas, o texto deve ser convertido em minutos.

### 8.1 `timeToMinutes`

```python
def timeToMinutes(time):
    hours = int(time[:2])
    minutes = int(time[3:])
    return hours * 60 + minutes
```

Exemplos:

```python
timeToMinutes("11h30")  # 690
timeToMinutes("09h45")  # 585
timeToMinutes("13h00")  # 780
```

O calculo e:

```text
horas x 60 + minutos
```

### 8.2 `minutesToTime`

```python
def minutesToTime(minutes):
    hours = minutes // 60
    mins = minutes % 60
    return str(hours).zfill(2) + "h" + str(mins).zfill(2)
```

Exemplos:

```python
minutesToTime(690)  # "11h30"
minutesToTime(585)  # "09h45"
minutesToTime(780)  # "13h00"
```

O operador `//` divide e descarta os decimais.

O operador `%` devolve o resto da divisao.

O metodo `zfill(2)` acrescenta um zero a esquerda quando necessario.

## 9. Decisao do estado de um servico

A funcao `getServiceStatus` decide entre:

- `charges`;
- `terminates`;
- `continues`.

### 9.1 Autonomia restante

```python
remainingAutonomy = int(autonomy) - int(kmsUsed) - int(kms)
```

Cada parte significa:

- `autonomy`: capacidade total da bateria em quilometros;
- `kmsUsed`: quilometros ja percorridos desde a ultima carga;
- `kms`: quilometros do novo servico.

Exemplo:

```text
autonomia = 175 km
km ja usados = 145 km
novo servico = 25 km
restante = 175 - 145 - 25 = 5 km
```

Como 5 km e menos de 15 km, o estado seria `charges`.

### 9.2 Tempo acumulado do condutor

```python
accumulatedMinutes = timeToMinutes(accumulatedTime)
serviceDuration = timeToMinutes(endTime) - timeToMinutes(startTime)
totalMinutes = accumulatedMinutes + serviceDuration
```

O condutor nao pode exceder cinco horas.

Como cinco horas correspondem a 300 minutos:

```python
300 - totalMinutes
```

calcula o tempo restante.

Se esse valor for menor que 30 minutos, o estado sera `terminates`.

### 9.3 Ordem das regras

A ordem esta escrita assim:

```python
if remainingAutonomy < 15:
    return "charges"
elif 300 - totalMinutes < 30:
    return "terminates"
else:
    return "continues"
```

A autonomia tem prioridade.

Se houver menos de 15 km restantes, o condutor nao pode continuar com aquele veiculo, mesmo que ainda haja tempo diario disponivel.

## 10. Atualizacao dos condutores

A funcao `updateDrivers` recebe os novos servicos e os dados antigos dos condutores.

### 10.1 Copiar os dados

```python
updatedDrivers = {
    name: info[:]
    for name, info in drivers.items()
}
```

Esta instrucao:

- percorre o dicionario original;
- cria uma nova entrada com o nome do condutor;
- copia a lista associada ao condutor.

O uso de `[:]` cria uma copia da lista.

Assim, alterar `updatedDrivers` nao altera diretamente `drivers`.

### 10.2 Percorrer os servicos

```python
for service in services:
```

Percorre todas as linhas de servico.

```python
driverName = service[1]
startTime = service[3]
endTime = service[4]
```

Obtem:

- o nome do condutor;
- o inicio;
- o fim.

### 10.3 Somar o tempo

```python
duration = timeToMinutes(endTime) - timeToMinutes(startTime)
previousTotal = timeToMinutes(updatedDrivers[driverName][1])
updatedDrivers[driverName][1] = minutesToTime(
    previousTotal + duration
)
```

Exemplo:

```text
acumulado anterior: 01h45
duracao do servico: 00h30
novo acumulado:     02h15
```

Um condutor com varios servicos recebe a soma de todos eles.

## 11. Atualizacao dos veiculos

A funcao `updateVehicles` recebe os novos servicos e os dados antigos dos veiculos.

### 11.1 Copiar os dados

```python
updatedVehicles = {
    plate: info[:]
    for plate, info in vehicles.items()
}
```

Cria um novo dicionario e copia todas as listas dos veiculos.

### 11.2 Obter os dados do servico

```python
plate = service[0]
kms = int(service[6])
status = service[7]
```

Obtem:

- a matricula;
- os quilometros;
- o estado.

### 11.3 Atualizar os quilometros

```python
updatedVehicles[plate][2] = (
    int(updatedVehicles[plate][2]) + kms
)
```

Soma os quilometros percorridos ao contador de quilometros desde a ultima carga completa.

### 11.4 Tratar recargas

```python
if status == "charges":
    updatedVehicles[plate][2] = 0
```

Na versao atual do codigo, o veiculo volta ao contador zero quando um servico termina com `charges`.

O conceito correto do enunciado e que o reset representa a bateria totalmente carregada. Em um periodo seguinte, o estado `standby` pode representar esse regresso ao servico.

## 12. Organizacao dos condutores ativos

A funcao `waiting4ServicesList` recebe condutores, veiculos e todos os servicos.

A sua finalidade e encontrar o ultimo servico conhecido de cada condutor ativo.

O algoritmo efetua:

1. copia dos servicos;
2. ordenacao pelo fim do servico;
3. guardar a representacao mais recente de cada condutor;
4. excluir condutores que terminaram ou estao a recarregar;
5. juntar a informacao do condutor e do veiculo.

A lista final coloca primeiro os condutores sem atividade acumulada, por
nome em ordem lexicografica inversa. Os restantes ficam ordenados pela hora
de disponibilidade e, em caso de empate, pelo nome em ordem inversa, como
nos outputs fornecidos.

Para cada condutor ativo, a lista final pode parecer assim:

```python
[
    "BB 99 CD",
    "Carlos Castro",
    "Xavier Smith",
    "09h45",
    "10h15",
    "baixa",
    "10",
    "continues",
    "01h45",
    "175",
    "145"
]
```

Os tres ultimos elementos sao:

```text
8 - tempo acumulado do condutor
9 - autonomia maxima do veiculo
10 - quilometros usados pelo veiculo
```

No `updateServices`, esses elementos permitem calcular diretamente:

- se o condutor chegou a tempo;
- se pode continuar;
- se esta a ultrapassar o limite diario;
- se o veiculo ainda tem autonomia.

## 13. Organizacao dos condutores sem veiculo

A funcao `waiting4VehiclesList` recebe a lista dos condutores ativos e o dicionario dos condutores.

Primeiro cria um conjunto com os condutores ativos:

```python
activeDrivers = {service[1] for service in waiting4Serv}
```

Um conjunto evita nomes repetidos.

Depois percorre todos os condutores:

```python
for driverName, driverInfo in drivers.items():
```

Quando o condutor nao esta ativo e ainda nao atingiu o limite diario:

```python
if accumulatedActivity <= 270:
    waitingDrivers.append((driverName, driverInfo[0]))
```

Guarda:

- o nome do condutor;
- a hora em que chegou.
- condutores com mais de 4h30 acumuladas nao voltam a entrar em espera,
  porque ja terminaram a atividade diaria.

Finalmente ordena pela hora de chegada e depois pelo nome:

```python
waitingDrivers.sort(
    key=lambda driver: (
        int(driver[1][:2]) * 60 + int(driver[1][3:]),
        driver[0]
    )
)
```

Assim, chega primeiro quem chegou mais cedo.

## 14. Ordenacao das reservas

No `updateServices`, a ordenacao das reservas e:

```python
reservationsOrdered = sorted(
    reservations,
    key=lambda reservation: (
        reservation[1],
        reservation[0]
    )
)
```

A chave contem:

```text
primeiro: hora de inicio
segundo: nome do cliente
```

Se duas reservas comecarem a mesma hora, o nome do cliente decide.

Exemplo:

```python
[
    "Zoe", "19h35", "19h45", "minibaixa", "15",
    "Michelle", "19h35", "19h40", "minibaixa", "15"
]
```

Michelle vem primeiro porque:

```text
"Michelle" < "Zoe"
```

em ordem lexicografica.

## 15. Escolha do condutor disponivel

Para cada reserva, a lista e reordenada usando primeiro a atividade
acumulada, depois a hora de disponibilidade e, em caso de empate, o nome
em ordem inversa.

```python
candidateStart = max(reservationStart, driverAvailability)
remainingAutonomy = autonomy - kmsUsed

if accumulatedMinutes + serviceDuration <= 300 and remainingAutonomy >= kms:
    selectedDriver = driverInfo
    startTime = candidateStart
    endTime = candidateStart + serviceDuration
```

Assim, uma reserva pode comecar depois da hora pedida se o condutor ainda
estiver ocupado. O programa preserva a duracao original. Se nenhum condutor
puder realizar a viagem sem exceder a autonomia ou as 5 horas, a reserva
nao e atribuida.

## 16. Estados criados pela planeacao

### 16.1 `continues`

O condutor continua em atividade com o mesmo veiculo.

O codigo atualiza:

```python
selectedDriver[3] = startTime
selectedDriver[4] = endTime
selectedDriver[6] = kms
selectedDriver[7] = status
selectedDriver[8] = novoAcumulado
selectedDriver[10] = kmsUsed + kms
```

Isto permite que o seguinte servico utilize o estado atualizado.

### 16.2 `charges`

O condutor e o veiculo precisam de recarregar.

O codigo cria uma entrada `standby`:

```python
rechargeTime = timeToMinutes(endTime) + 60
standbyTime = ...

services.append([
    plate,
    driver,
    "_no_client_",
    standbyTime,
    standbyTime,
    "_no_circuit_",
    0,
    "standby"
])
```

Esta entrada representa o momento em que o condutor e o veiculo ficam novamente disponiveis.
O tempo acumulado do condutor e atualizado pelo servico, mas nao pelo
intervalo `standby`.

### 16.3 `terminates`

O condutor atingiu o limite ou ficou com menos de 30 minutos diarios disponiveis.

Nesse caso:

```python
availableDrivers.remove(selectedDriver)
```

O condutor deixa de estar disponivel para novas reservas nesse dia.

Se existir um condutor sem veiculo, o veiculo terminado pode ser atribuido ao primeiro condutor em espera:

```python
newDriver = waitingForVehicle.pop(0)
```

Depois e criada uma entrada `standby`.
O novo condutor e acrescentado a fila de ativos com o mesmo veiculo e pode
receber reservas seguintes.

Um servico que ja estava em curso e continua para alem do fim do periodo e
representado por uma entrada `standby`, para preservar a hora em que o
condutor e o veiculo voltam a estar disponiveis. Esta entrada nao acrescenta
tempo de conducao nem quilometros.

## 17. Escrita dos ficheiros

### 17.1 `writeDriversFile`

Esta funcao cria uma copia dos dados:

```python
drivers = deepcopy(drivers)
```

Depois ordena por nome:

```python
driversOrdered = sorted(
    drivers.items(),
    key=lambda item: item[0]
)
```

Constrói o texto com:

```python
driversContent = "\n".join(...)
```

`"\n".join(...)` transforma uma lista de linhas numa unica string separada por novas linhas.

Cria a pasta de saida:

```text
output11-13/
```

Depois escreve:

```text
collaborators11-13.txt
```

### 17.2 `writeVehiclesFile`

Ordena por marca e matricula:

```python
key=lambda item: (
    item[1][0],
    item[0]
)
```

O primeiro elemento da chave e a marca.

O segundo elemento e a matricula.

Cria a pasta:

```text
output11-13/
```

Escreve:

```text
cars11-13.txt
```

### 17.3 `writeServicesFile`

Ordena os servicos por:

1. hora de fim;
2. matricula.

```python
services.sort(
    key=lambda service: (
        service[4],
        service[0]
    )
)
```

Depois cria:

```text
running11-13.txt
```

## 18. Exception de inconsistencia

A funcao `checkFileHead` compara:

- periodo no nome do ficheiro;
- periodo no cabecalho.

Exemplo de nome:

```text
cars11-13.txt
```

O programa extrai:

```text
11-13
```

Exemplo de cabecalho:

```text
Period:
09h00 - 11h00
```

O programa transforma em:

```text
09-11
```

Como `11-13` e diferente de `09-11`, lanca a excecao.

## 19. Exemplos de chamadas Python

Chamar a funcao diretamente a partir de Python:

```python
update(
    "11-13",
    "collaborators09-11.txt",
    "cars09-11.txt",
    "running09-11.txt",
    "reservations11-13.txt"
)
```

Chamar pelo terminal:

```powershell
python eTVDE.py 11-13 collaborators09-11.txt cars09-11.txt running09-11.txt reservations11-13.txt
```

## 20. Pontos importantes para estudar

### Dicionario

Um dicionario usa uma chave para encontrar um valor:

```python
driver = drivers["Carlos Castro"]
```

### Lista

Uma lista usa numeros para encontrar elementos:

```python
driver[0]
driver[1]
```

### LAMBDA

Uma lambda e uma pequena funcao usada apenas numa ordenacao:

```python
lambda reservation: (
    reservation[1],
    reservation[0]
)
```

Esta lambda diz que a ordenacao usa:

1. hora de inicio;
2. nome do cliente.

### Conjunto

Um conjunto nao guarda elementos repetidos:

```python
activeDrivers = {"Ana", "Carlos"}
```

Pode verificar-se se um nome esta no conjunto:

```python
"Ana" in activeDrivers
```

### Copia superficial

Neste codigo, `info[:]` copia a lista, mas nao modifica o dicionario principal.

No formato usado pelo projeto, isto e suficiente porque cada lista contem apenas strings e nao outras listas.

## 21. Resumo visual

```text
Ficheiro .txt
  -> getInfo
  -> dicionarios ou listas
  -> waiting4ServicesList
  -> waiting4VehiclesList
  -> updateServices
  -> updateDrivers
  -> updateVehicles
  -> outputStatus
  -> novos ficheiros .txt
```
