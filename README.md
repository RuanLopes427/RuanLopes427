<p align="center">
  <picture>
    <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="perfil/img/topo-celular-escuro.svg">
    <source media="(max-width: 600px)" srcset="perfil/img/topo-celular-claro.svg">
    <source media="(prefers-color-scheme: dark)" srcset="perfil/img/topo-escuro.svg">
    <img src="perfil/img/topo-claro.svg" width="100%" alt="Ruan Lopes. Backend com Java e Spring Boot, Recife-PE. Eu conheço a regra antes dela virar código.">
  </picture>
</p>

<p align="center">
  <a href="https://ruanlopes427.github.io/portfolio/"><picture><source media="(prefers-color-scheme: dark)" srcset="perfil/img/botao-portfolio-escuro.svg"><img src="perfil/img/botao-portfolio-claro.svg" height="38" alt="Portfólio"></picture></a>
  <a href="https://www.linkedin.com/in/ruan-lopes-8556573b0"><picture><source media="(prefers-color-scheme: dark)" srcset="perfil/img/botao-linkedin-escuro.svg"><img src="perfil/img/botao-linkedin-claro.svg" height="38" alt="LinkedIn"></picture></a>
</p>

Desenvolvo **backend com Java e Spring Boot** em projetos pessoais e curso Análise e Desenvolvimento de Sistemas. No trabalho, em uma distribuidora de autopeças com 15 filiais, criei um pipeline em Python e PostgreSQL que roda em produção todos os dias.

## Projetos

<p align="center">
  <a href="https://github.com/RuanLopes427/stockflow-springboot"><picture><source media="(prefers-color-scheme: dark)" srcset="perfil/img/stockflow-escuro.svg"><img src="perfil/img/stockflow-claro.svg" width="410" alt="StockFlow: API REST de controle de estoque em Java e Spring Boot. O saldo só muda por movimentação, e erro se corrige com estorno."></picture></a>
  <a href="https://github.com/RuanLopes427/auditoria-frete-cte"><picture><source media="(prefers-color-scheme: dark)" srcset="perfil/img/auditoria-escuro.svg"><img src="perfil/img/auditoria-claro.svg" width="410" alt="Auditoria de Frete CT-e: pipeline em Python e PostgreSQL que encontra frete CIF cobrado da empresa por engano."></picture></a>
</p>

**[StockFlow](https://github.com/RuanLopes427/stockflow-springboot)**, projeto pessoal em desenvolvimento

- Lock otimista: duas alterações simultâneas no mesmo produto não se sobrescrevem, e o conflito vira 409
- Erros padronizados (RFC 9457) e mais de 180 testes automatizados
- Ainda por fazer: pedidos de compra, relatórios, Spring Security com JWT, Testcontainers e CI

**[Auditoria de Frete CT-e](https://github.com/RuanLopes427/auditoria-frete-cte)**, em produção desde 2026

- Classifica cerca de 1.270 documentos por dia, com aviso por e-mail dos casos novos
- Cliente de API REST com JWT, paginação e limite de 2 requisições por minuto
- Carga idempotente: reprocessar um documento atualiza o registro, sem duplicar

<sub>Os números dentro dos cards são fictícios. O repositório público da auditoria também usa dados sintéticos.</sub>

## Outros projetos

| Projeto | O que é | Tecnologias |
|---|---|---|
| [workshop-springboot-jpa](https://github.com/RuanLopes427/workshop-springboot-jpa) | Minha primeira API com Spring Boot, do curso Java COMPLETO (Nelio Alves), adaptada para o Spring Boot 4 | Java, Spring Boot, JPA |
| [demo-dao-jdbc](https://github.com/RuanLopes427/demo-dao-jdbc) | CRUD com JDBC e padrão DAO, do mesmo curso | Java, JDBC, MySQL |
| [SistemaVendas](https://github.com/RuanLopes427/SistemaVendas) | Vendas no console para praticar orientação a objetos, com Pix, cartão e boleto simulados | Java |
| [Análise Logística e Supply Chain](https://github.com/RuanLopes427/Projeto-Suplly-Chain) | Painel de vendas, frete e curva ABC de clientes, com base simulada | Power BI, DAX, Star Schema |
| [People Analytics](https://github.com/RuanLopes427/Projeto-RH) | Turnover e risco de saída em uma base pública de 1.470 colaboradores | SQL Server, Power BI, DAX |

## Tecnologias

<picture><source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=java,spring,hibernate,postgres,docker,maven,python,githubactions,git,idea&theme=dark"><img src="https://skillicons.dev/icons?i=java,spring,hibernate,postgres,docker,maven,python,githubactions,git,idea&theme=light" height="44" alt="Java, Spring, Hibernate, PostgreSQL, Docker, Maven, Python, GitHub Actions, Git e IntelliJ IDEA"></picture>

- **Nos projetos pessoais:** Java, Spring Boot, Spring Data JPA, Hibernate, Flyway, JUnit 5, Mockito, Docker Compose e Maven
- **No trabalho:** Python, SQL, PostgreSQL, GitHub Actions, Power BI e DAX

## Formação

- **Análise e Desenvolvimento de Sistemas**, UNINTER, 2026 a 2028 (cursando)
- **SQL Impressionador** (90h), **Power BI Impressionador** (118h) e **Algoritmos e Lógica de Programação**, Hashtag Treinamentos

## Últimos commits

Commit publicado é como movimentação no StockFlow: não se apaga, se estorna com `git revert`.

<!-- commits:inicio -->
| Nº | Data | Repositório | Commit |
|---:|---|---|---|
| 136 | 26/12 | [portfolio](https://github.com/RuanLopes427/portfolio) | [Atualiza projetos e textos do portfólio](https://github.com/RuanLopes427/portfolio/commit/92ff9ea9ee0bd8ab089370a93f5e876067147adf) |
| 134 | 25/12 | [stockflow-springboot](https://github.com/RuanLopes427/stockflow-springboot) | [docs: documenta movimentações de estoque no README](https://github.com/RuanLopes427/stockflow-springboot/commit/16fec516ccdca66b07f646bd0235a55a95aacfd2) |
| 133 | 25/12 | [stockflow-springboot](https://github.com/RuanLopes427/stockflow-springboot) | [feat: trata conflitos de concorrência com resposta 409](https://github.com/RuanLopes427/stockflow-springboot/commit/9e91eb4bc3483fdbc2535ee3624faae785db561a) |
| 132 | 25/12 | [stockflow-springboot](https://github.com/RuanLopes427/stockflow-springboot) | [feat: adiciona endpoint de estorno de movimentação](https://github.com/RuanLopes427/stockflow-springboot/commit/4a094557766d18eaf9d00b0d4e68777fb5369211) |
| 131 | 25/12 | [stockflow-springboot](https://github.com/RuanLopes427/stockflow-springboot) | [test: corrige saldo esperado no teste de estorno](https://github.com/RuanLopes427/stockflow-springboot/commit/098de7fed62926030c9c447e4f9d83ba8bac3f97) |
<!-- commits:fim -->

## Contato

Quer comentar um dos projetos, sugerir uma melhoria ou trocar ideia sobre backend? Abra uma issue no repositório ou fale comigo no [LinkedIn](https://www.linkedin.com/in/ruan-lopes-8556573b0).
