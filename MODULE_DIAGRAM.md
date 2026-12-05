# Diagrama das relacoes entre modulos

## 1. Relacao entre os quatro ficheiros

```mermaid
flowchart LR
    ET["eTVDE.py<br/>Orquestra tudo"]
    GI["getInfo.py<br/>Le ficheiros"]
    PL["planning.py<br/>Faz planeamento"]
    OS["outputStatus.py<br/>Escreve resultados"]

    ET --> GI
    ET --> PL
    ET --> OS

    GI -->|"dados organizados"| PL
    PL -->|"dados atualizados"| OS
```

`eTVDE.py` e o modulo principal. Cada seta representa uma chamada de uma funcao ou a entrega de dados.

## 2. Sub-diagrama: leitura dos ficheiros

```mermaid
flowchart TD
    D["Ficheiro dos condutores"] --> RD["readDriversFile"]
    V["Ficheiro dos veiculos"] --> RV["readVehiclesFile"]
    S["Ficheiro dos servicos"] --> RS["readServicesFile"]
    R["Ficheiro das reservas"] --> RR["readReservationsFile"]

    RD --> CH["checkFileHead"]
    RV --> CH
    RS --> CH
    RR --> CH

    RD --> DD["dicionario: nome - dados do condutor"]
    RV --> VD["dicionario: matricula - dados do veiculo"]
    RS --> SL["lista de listas: servicos"]
    RR --> RL["lista de listas: reservas"]
```

Todas as funcoes de leitura chamam `checkFileHead`, porque o periodo escrito no nome do ficheiro tem de coincidir com o periodo do cabecalho.

## 3. Sub-diagrama: organizacao das listas de espera

```mermaid
flowchart TD
    DD["Dicionario de condutores"] --> WVS["waiting4ServicesList"]
    VD["Dicionario de veiculos"] --> WVS
    SL["Lista de servicos"] --> WVS

    WVS --> WITHV["Condutores com veiculo<br/>waiting4Serv"]

    WITHV --> WVV["waiting4VehiclesList"]
    DD --> WVV
    WVV --> NOV["Condutores sem veiculo<br/>waiting4Vehic"]
```

O primeiro resultado indica quem pode trabalhar.

O segundo resultado indica quem esta a espera de um veiculo.

## 4. Sub-diagrama: atribuicao das reservas

```mermaid
flowchart TD
    RL["Lista de reservas"] --> ORDER["Ordenar por hora de inicio<br/>Depois por nome do cliente"]
    WITHV["Condutores com veiculo"] --> US["updateServices"]
    VD["Veiculos"] --> US
    NOV["Condutores sem veiculo"] --> US
    ORDER --> US

    US --> STATUS["getServiceStatus"]
    STATUS --> CONT["continues"]
    STATUS --> CHARGE["charges"]
    STATUS --> END["terminates"]

    CONT --> NEW["Nova entrada de servico"]
    CHARGE --> ST["Entrada standby apos recarga"]
    END --> ST2["Entrada standby para novo condutor"]
    NEW --> NS["Lista de novos servicos"]
    ST --> NS
    ST2 --> NS
```

`getServiceStatus` decide o estado usando:

- autonomia restante do veiculo;
- tempo acumulado do condutor;
- duracao do novo servico.

## 5. Sub-diagrama: atualizacao dos condutores

```mermaid
flowchart TD
    NS["Lista de novos servicos"] --> UD["updateDrivers"]
    DD["Dicionario antigo de condutores"] --> UD

    UD --> COPY["Copiar todos os condutores"]
    COPY --> LOOP["Percorrer cada servico"]
    LOOP --> NAME["Obter nome do condutor"]
    NAME --> TIME["Obter inicio e fim"]
    TIME --> CALC["Calcular duracao"]
    CALC --> SUM["Somar ao tempo acumulado"]
    SUM --> NEWD["Dicionario novo de condutores"]
```

Esta funcao nao altera diretamente o dicionario antigo.

Cria primeiro uma copia e modifica apenas essa copia.

## 6. Sub-diagrama: atualizacao dos veiculos

```mermaid
flowchart TD
    NS["Lista de novos servicos"] --> UV["updateVehicles"]
    VD["Dicionario antigo de veiculos"] --> UV

    UV --> COPY["Copiar todos os veiculos"]
    COPY --> LOOP["Percorrer cada servico"]
    LOOP --> PLATE["Obter matricula"]
    PLATE --> KM["Obter quilometros"]
    KM --> SUM["Somar quilometros ao contador"]
    SUM --> STATE{"Estado e charges?"}
    STATE -->|"Sim"| ZERO["Colocar contador a zero"]
    STATE -->|"Nao"| KEEP["Manter contador atualizado"]
    ZERO --> NEWV["Dicionario novo de veiculos"]
    KEEP --> NEWV
```

Os veiculos que nao aparecem em nenhum servico mantêm os dados anteriores.

## 7. Sub-diagrama: escrita dos ficheiros

```mermaid
flowchart TD
    NEWD["Condutores atualizados"] --> WD["writeDriversFile"]
    NEWV["Veiculos atualizados"] --> WV["writeVehiclesFile"]
    NS["Servicos atualizados"] --> WR["writeServicesFile"]

    WD --> OUT1["outputPeriodo/<br/>collaboratorsPeriodo.txt"]
    WV --> OUT2["outputPeriodo/<br/>carsPeriodo.txt"]
    WR --> OUT3["outputPeriodo/<br/>runningPeriodo.txt"]
```

Antes da escrita, os dados sao ordenados:

- condutores por nome;
- veiculos por marca e matricula;
- servicos por hora de fim e matricula.

## 8. Sub-diagrama: execucao completa

```mermaid
flowchart TD
    START["Utilizador executa eTVDE.py"] --> ARGS["Recebe periodo e quatro ficheiros"]
    ARGS --> READ["getInfo.py le todos os ficheiros"]
    READ --> WAIT["Criar listas de condutores"]
    WAIT --> PLAN["planning.py atribui reservas"]
    PLAN --> DR["Atualizar condutores"]
    DR --> VEH["Atualizar veiculos"]
    VEH --> WRITE["outputStatus.py escreve resultados"]
    WRITE --> END["Tres ficheiros na pasta output"]
```

Este ultimo diagrama resume o projeto inteiro.

## Relacoes principais

### `eTVDE.py`

E o modulo principal.

Chama:

- `getInfo.py` para ler os ficheiros;
- `planning.py` para atualizar os dados;
- `outputStatus.py` para escrever os resultados.

### `getInfo.py`

Le a informacao dos ficheiros de texto e cria estruturas Python.

Funcoes principais:

- `readDriversFile`;
- `readVehiclesFile`;
- `readServicesFile`;
- `readReservationsFile`;
- `checkFileHead`;
- `waiting4ServicesList`;
- `waiting4VehiclesList`.

Produz:

- dicionario de condutores;
- dicionario de veiculos;
- lista de servicos;
- lista de reservas;
- lista de condutores ativos;
- lista de condutores sem veiculo.

### `planning.py`

Aplica as regras de planeamento.

Funcoes principais:

- `timeToMinutes`;
- `minutesToTime`;
- `getServiceStatus`;
- `updateServices`;
- `updateDrivers`;
- `updateVehicles`.

Recebe os dados organizados por `getInfo.py` e devolve os dados atualizados.

### `outputStatus.py`

Transforma os dados atualizados em ficheiros de texto.

Funcoes principais:

- `writeDriversFile`;
- `writeVehiclesFile`;
- `writeServicesFile`.

Escreve:

- `collaborators...txt`;
- `cars...txt`;
- `running...txt`.

## Sequencia simplificada

```mermaid
sequenceDiagram
    participant U as Utilizador
    participant E as eTVDE.py
    participant G as getInfo.py
    participant P as planning.py
    participant O as outputStatus.py

    U->>E: Executa o programa com cinco argumentos
    E->>G: Ler condutores
    G-->>E: Dicionario de condutores
    E->>G: Ler veiculos
    G-->>E: Dicionario de veiculos
    E->>G: Ler servicos
    G-->>E: Lista de servicos
    E->>G: Ler reservas
    G-->>E: Lista de reservas

    E->>G: Organizar condutores ativos
    G-->>E: Lista waiting4Services
    E->>G: Organizar condutores sem veiculo
    G-->>E: Lista waiting4Vehicles

    E->>P: Planejar os novos servicos
    P-->>E: Lista de servicos atualizada
    E->>P: Atualizar condutores
    P-->>E: Dicionario de condutores atualizado
    E->>P: Atualizar veiculos
    P-->>E: Dicionario de veiculos atualizado

    E->>O: Escrever condutores
    E->>O: Escrever veiculos
    E->>O: Escrever servicos
    O-->>U: Tres ficheiros de saida
```
