# Trabalho Prático 1 - Unidade 2

Disciplina: Resolução de Problemas com Grafos
Professor: Ricardo Carubbi


# Link do Video: https://drive.google.com/file/d/1UqqVGpLN1QxnyHj0Mq3achoCjw1Yayvz/view?usp=sharing

## Alunos

* Bernardo Pinheiro 
* Marcelo Kalsovik Junior
* Guilherme Abrunheiro De Souza

## Descrição

O projeto implementa um grafo não direcionado que representa os estados do Nordeste do Brasil.

* Cada vértice representa um estado
* Cada aresta representa uma fronteira terrestre entre dois estados

O objetivo é aplicar os algoritmos clássicos de:
* Busca em Largura (BFS)
* Busca em Profundidade (DFS)

para analisar conectividade, caminhos e ordem de visita no grafo.

## Mapeamento dos Estados
Os estados foram organizados em ordem alfabética e associados a índices numéricos:

0 - Alagoas
1 - Bahia
2 - Ceará
3 - Maranhão
4 - Paraíba
5 - Pernambuco
6 - Piauí
7 - Rio Grande Do Norte
8 - Sergipe

## 📁 Estrutura do Projeto

trabalho-bfs-dfs/
├── README.md
├── dados/
│   └── nordeste.txt
└── src/
    ├── main.py
    ├── graph.py
    ├── breadth_first_paths.py
    └── depth_first_paths.py



## Como executar

1. Acesse a pasta do projeto:
cd trabalho-bfs-dfs/src

2. Execute o programa:
python3 main.py

3. Informe:
* Estado de origem (0 a 8)
* Estado de destino (0 a 8)

## Funcionalidades do Programa

O programa responde às seguintes questões:
* ✔ É possível sair do estado de origem e chegar ao destino?
* ✔ Qual o caminho encontrado pela BFS?
* ✔ Qual o caminho encontrado pela DFS?
* ✔ Quais estados são alcançáveis a partir da origem?
* ✔ Qual a ordem de visita na BFS?
* ✔ Qual a ordem de visita na DFS?

## Conclusão

Este trabalho demonstra a aplicação prática de algoritmos fundamentais de grafos em um problema real, permitindo analisar conectividade, caminhos e comportamento de diferentes estratégias de busca.


