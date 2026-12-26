# Ruan Lopes

Desenvolvo **backend com Java e Spring Boot** em projetos pessoais e curso Análise e Desenvolvimento de Sistemas. No trabalho, em uma distribuidora de autopeças, criei um pipeline em Python e PostgreSQL que roda em produção todos os dias.

## Projetos

### [StockFlow](https://github.com/RuanLopes427/stockflow-springboot)

`Java` `Spring Boot` `Spring Data JPA` `PostgreSQL` `Flyway` `Docker Compose`

API REST de controle de estoque para uma pequena distribuidora. Projeto pessoal, em desenvolvimento.

- O saldo só muda por movimentações imutáveis, e erros são corrigidos com estorno
- Lock otimista: duas alterações simultâneas no mesmo produto não se sobrescrevem
- Erros padronizados (RFC 9457) e mais de 180 testes automatizados
- **Agora:** pedidos de compra. **Depois:** Spring Security com JWT, Testcontainers e CI

### [Auditoria de Frete CT-e](https://github.com/RuanLopes427/auditoria-frete-cte)

`Python` `PostgreSQL` `SQL` `API REST` `GitHub Actions`

Pipeline em produção que encontra frete cobrado indevidamente. O repositório público usa dados sintéticos.

- Cliente de API REST com JWT, paginação e limite de 2 requisições por minuto
- Carga idempotente: reprocessar um documento atualiza o registro, sem duplicar
- Execução diária na nuvem, com aviso por e-mail dos casos novos

### Estudos

- [workshop-springboot-jpa](https://github.com/RuanLopes427/workshop-springboot-jpa): minha primeira API com Spring Boot, feita no curso Java COMPLETO, do professor Nelio Alves, e adaptada para o Spring Boot 4
- [demo-dao-jdbc](https://github.com/RuanLopes427/demo-dao-jdbc): CRUD com JDBC e padrão DAO, do mesmo curso
- [SistemaVendas](https://github.com/RuanLopes427/SistemaVendas): orientação a objetos em Java, no console

## Tecnologias

| | |
|---|---|
| **Em projetos pessoais** | Java, Spring Boot, Spring Data JPA, Flyway, JUnit 5, Mockito, Docker Compose, Maven |
| **No trabalho** | Python, SQL, PostgreSQL, GitHub Actions, Power BI |

## Contato

Quer comentar um dos projetos, sugerir uma melhoria ou trocar ideia sobre backend? Abra uma issue no repositório ou fale comigo no [LinkedIn](https://www.linkedin.com/in/ruan-lopes-8556573b0).
