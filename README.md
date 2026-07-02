# Computação Paralela com AWS EMR

Repositório desenvolvido para a disciplina de **Sistemas Distribuídos**, do curso de **Ciência da Computação** da **Universidade Federal de Alagoas (UFAL)**.

## Sobre o Projeto

Este projeto tem como objetivo estudar e demonstrar, na prática, os conceitos de computação paralela e processamento distribuído utilizando o modelo **MapReduce**, através de um experimento real de processamento distribuído em nuvem, utilizando Hadoop Streaming em um cluster no **AWS Elastic MapReduce (EMR)**.

Como parte do estudo comparativo, também foi desenvolvido um experimento de processamento local utilizando PySpark no Google Colab, disponível separadamente:

🔗 **Experimento local (Google Colab):** [https://colab.research.google.com/drive/18-E7zoq4tHwwvwRLLTCmV6KFQ5nyJRep?usp=sharing](https://colab.research.google.com/drive/18-E7zoq4tHwwvwRLLTCmV6KFQ5nyJRep?usp=sharing)

O trabalho é fundamentado no artigo científico:

> **The Performance of MapReduce: An In-depth Study**
> Dawei Jiang, Beng Chin Ooi, Lei Shi, Sai Wu — National University of Singapore
> Published in VLDB 2010
> [https://vldb.org/pvldb/vol3/E03.pdf](https://vldb.org/pvldb/vol3/E03.pdf)

## Objetivos

- Compreender como o AWS EMR gerencia clusters para processamento de Big Data;
- Estudar o comportamento da escalabilidade em jobs MapReduce;
- Implementar um experimento prático de processamento distribuído em nuvem;
- Comparar os resultados com um experimento equivalente em ambiente local (ver link do Colab acima).

## Estrutura do Repositório

```
├── mapper.py               # Script de mapeamento (Hadoop Streaming)
├── reducer.py              # Script de redução (Hadoop Streaming)
├── scripts/                # Scripts auxiliares de execução no cluster EMR
├── docs/                   # Documentação e relatório do projeto
│   └── relatorio.pdf
├── apresentacao/           # Slides da apresentação
│   └── apresentacao.pptx
└── README.md
```

## 🛠️ Tecnologias Utilizadas

- **Apache Hadoop (Hadoop Streaming)** — processamento MapReduce na nuvem
- **AWS Elastic MapReduce (EMR)** — cluster gerenciado na AWS
- **Amazon S3** — armazenamento de dados de entrada e saída
- **Python 3**

## 👩‍💻 Autoras

Projeto desenvolvido por estudantes do curso de Ciência da Computação — Instituto de Computação, UFAL:

- **Lívia Santos** — [lass@ic.ufal.br](mailto:lass@ic.ufal.br)
- **Maria Nascimento** — [masn@ic.ufal.br](mailto:masn@ic.ufal.br)
- **Tatiane Araujo** — [tma@ic.ufal.br](mailto:tma@ic.ufal.br)