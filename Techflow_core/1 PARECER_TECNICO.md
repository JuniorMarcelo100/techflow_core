# TECHFLOW CORE
# PARECER TÉCNICO — SELEÇÃO DA ARQUITETURA

**Responsável:** Marcelo Jr.  
**Linguagem:** Python 3.x  
**Arquitetura escolhida:** Console / CLI

---

## 1. Análise comparativa das arquiteturas

### Console / CLI
A arquitetura CLI utiliza o terminal para receber comandos e apresentar informações. É leve, possui baixa complexidade inicial e facilita a automação de tarefas.

### Web
A arquitetura Web funciona por meio de navegadores e servidores. Oferece interfaces visuais mais elaboradas e facilita o acesso por diferentes dispositivos, mas exige uma estrutura de desenvolvimento mais complexa.

### Desktop
A arquitetura Desktop utiliza aplicações instaladas diretamente nos computadores. Permite interfaces gráficas próprias, mas pode exigir maior esforço de desenvolvimento e manutenção.

---

## 2. Justificativa da escolha da arquitetura CLI

A interface Web ganha no aspecto visual, mas o terminal oferece vantagens em agilidade e automação. Em vez de depender de diversas interações com telas, operações podem ser realizadas diretamente por comandos, facilitando tarefas repetitivas. Além disso, a arquitetura CLI permite executar o sistema com uma estrutura mais leve e econômica.

Para o TechFlow Core, a arquitetura CLI foi escolhida por apresentar melhor adequação ao orçamento, ao prazo e aos recursos disponíveis no laboratório SENAI. O sistema precisa realizar operações de cadastro, listagem, busca, atualização e exclusão de demandas, não necessitando inicialmente de uma interface gráfica elaborada.

A escolha também permite concentrar os esforços no desenvolvimento das funcionalidades principais, reduzindo a complexidade inicial e facilitando os testes. Futuramente, o projeto poderá evoluir para uma interface Web ou Desktop, aproveitando a organização modular do código.

---

## 3. Justificativa da escolha do Python

O Python foi escolhido porque permite desenvolver o TechFlow Core com rapidez e simplicidade, características importantes para cumprir os prazos estabelecidos. Sua sintaxe acessível facilita o aprendizado e permite que a equipe concentre seus esforços na resolução dos problemas do projeto.

Outro fator importante é seu amplo ecossistema de bibliotecas e ferramentas, que oferece recursos prontos para diversas necessidades, reduzindo o tempo gasto com configurações e desenvolvimento de estruturas básicas.

Além disso, Python é uma linguagem amplamente conhecida e utilizada por programadores, possui suporte multiplataforma e permite futuras expansões do sistema. Dessa forma, representa uma escolha adequada às necessidades técnicas e às limitações atuais do projeto.

---

## 4. Defesa técnica perante o Comitê de Arquitetura

### Pergunta 1
**Por que escolher CLI em vez de Web?**

A interface Web ganha no visual, mas o terminal ganha na agilidade e na automação. Ele permite resolver tarefas repetitivas rapidamente, executar operações em ambientes leves e construir uma base econômica para evoluir o sistema futuramente.

### Pergunta 2
**Por que escolher Python em vez de Java ou C#?**

Python foi escolhido porque precisamos entregar rapidamente sem comprometer a produtividade da equipe. Sua sintaxe direta, facilidade de aprendizado e amplo ecossistema permitem focar nas necessidades do projeto, em vez de gastar muito tempo preparando estruturas complexas.

---

**Projeto:** TechFlow Core  
**Entregável:** Parecer Técnico de Seleção da Arquitetura  
**Etapa:** 04