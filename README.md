# ARCA SYSTEM

> Sistema de gerenciamento financeiro pessoal desenvolvido em Python.
> Um projeto LevelFlux.

![Versão](https://img.shields.io/badge/Versão-0.5-blue)
![Python](https://img.shields.io/badge/Python-3.x-yellow)
![Status](https://img.shields.io/badge/Status-Em%20desenvolvimento-green)
![Testes](https://img.shields.io/badge/Testes-11%2F11-green)

## Sobre o projeto

O ARCA é um projeto autoral desenvolvido durante minha graduação em Análise e Desenvolvimento de Sistemas (ADS), com o objetivo de aplicar conhecimentos de programação na resolução de problemas financeiros do cotidiano.

O sistema evolui conforme avanço nos estudos, incorporando novos conceitos, funcionalidades e tecnologias.

O objetivo de longo prazo é transformar o ARCA em uma plataforma SaaS de gerenciamento financeiro pessoal.

## Versão atual — V0.5

### Funcionalidades

- Cadastro de salário.
- Cadastro de múltiplas dívidas.
- Identificação individual de dívidas por nome e valor.
- Exibição de dívidas cadastradas.
- Remoção individual de dívidas.
- Atualização de nomes e valores.
- Cálculo automático do total de dívidas.
- Consulta de saldo disponível.
- Classificação da situação financeira.
- Menu interativo.
- Validação de opções numéricas.
- Organização do código em funções.

## Implementação CRUD

O ARCA utiliza as quatro operações fundamentais de gerenciamento de dados.

| Operação | Funcionalidade    |
| -------- | ----------------- |
| Create   | Cadastrar dívidas |
| Read     | Exibir dívidas    |
| Update   | Atualizar dívidas |
| Delete   | Remover dívidas   |

## Tecnologias utilizadas

- Python
- Visual Studio Code
- Git
- GitHub

## Conceitos aplicados

- Variáveis e tipos de dados.
- Operadores aritméticos e lógicos.
- Estruturas condicionais.
- Laços de repetição (for e while).
- Contadores e acumuladores.
- Funções e parâmetros.
- Retorno de valores.
- Modularização de código.
- Listas e listas aninhadas.
- Indexação de listas.
- Mutabilidade.
- Desempacotamento de listas.
- Métodos append() e pop().
- Operações CRUD.

## Como executar

É necessário ter o Python instalado.

Clone o repositório ou baixe os arquivos do projeto.

No terminal, execute:

```bash
python arca_v0_5.py
```

Não é necessário instalar bibliotecas externas.

## Menu principal

```text
================================
       ARCA SYSTEM V0.5
================================
[1] Cadastrar salário
[2] Cadastrar dívidas
[3] Consultar saldo
[4] Remover dívida
[5] Atualizar dívida
[6] Exibir dívidas cadastradas
[7] Sair do sistema
```

## Evolução do projeto

| Versão | Desenvolvimento                            |
| ------ | ------------------------------------------ |
| V0.1   | Cálculo financeiro básico                  |
| V0.2   | Cadastro de múltiplas dívidas              |
| V0.3   | Menu interativo                            |
| V0.4   | Modularização com funções                  |
| V0.4.1 | Correção de bugs                           |
| V0.5   | Gerenciamento individual de dívidas e CRUD |

## Testes

A versão V0.5 foi submetida a 11 testes funcionais manuais.

- Testes realizados: 11
- Testes aprovados: 11
- Testes reprovados: 0

Data dos testes: 06/12/2026.

## Roadmap

- [x] V0.1 — Cálculo financeiro básico.
- [x] V0.2 — Cadastro de múltiplas dívidas.
- [x] V0.3 — Menu interativo.
- [x] V0.4 — Modularização.
- [x] V0.4.1 — Correção de bugs.
- [x] V0.5 — Gerenciamento de dívidas.
- [ ] V0.6 — Dicionários e registros detalhados.
- [ ] V0.7 — Armazenamento permanente de dados.
- [ ] V0.8 — Relatórios financeiros.
- [ ] V0.9 — Interface gráfica.
- [ ] V1.0 — Primeira versão completa.
- [ ] ARCA Web.
- [ ] Plataforma SaaS.

## Limitações atuais

- Os dados são mantidos apenas durante a execução.
- Um novo cadastro substitui a lista anterior de dívidas.
- Entradas não numéricas podem causar erros.
- Valores negativos ainda são aceitos.
- A interface funciona exclusivamente pelo terminal.

## Status

Em desenvolvimento contínuo.

## Desenvolvedor

**Leandro Istenes de Oliveira**

Estudante de Análise e Desenvolvimento de Sistemas.

Projeto desenvolvido sob a identidade **LevelFlux**.

---

ARCA SYSTEM | LEVELFLUX
