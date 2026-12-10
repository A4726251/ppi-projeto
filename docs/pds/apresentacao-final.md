# Apresentação final — IFCM Cuida

**Duração total:** 7 minutos  
**Aplicação publicada:** https://ifcmcuida.vercel.app  
**Repositório:** https://github.com/A4726251/ppi-projeto  
**GitHub Projects:** https://github.com/users/A4726251/projects/1

Este roteiro atende aos três pontos solicitados para a apresentação: contexto, tecnologias e demonstração da aplicação na nuvem. Todos os integrantes devem participar.

## Distribuição do tempo

| Parte | Integrante | Tempo |
|---|---|---:|
| Contexto, problema, público-alvo e solução | Alysson | 1min30s |
| Tecnologias utilizadas | Pedro | 1min30s |
| Demonstração na nuvem e encerramento | Arthur | 4min |
| **Total** | **Todos** | **7 minutos** |

A distribuição pode ser ajustada pelo grupo, desde que todos falem e o tempo total seja respeitado.

## 1. Contexto do projeto — 1min30s

**Alysson:**

“Nosso projeto se chama IFCM Cuida. Ele foi desenvolvido com o objetivo de facilitar o registro e o acompanhamento de problemas relacionados à infraestrutura da instituição.

Identificamos que situações como problemas elétricos, hidráulicos, equipamentos danificados e questões de limpeza podem demorar a ser comunicadas e resolvidas quando não existe um sistema centralizado para registrar essas ocorrências.

O público-alvo da aplicação é formado por alunos, professores, funcionários e responsáveis pela gestão da infraestrutura.

Para solucionar esse problema, desenvolvemos uma plataforma na qual os usuários podem registrar ocorrências, informar sua categoria, localização e descrição, além de anexar fotografias para facilitar a identificação do problema.

Assim, buscamos organizar as solicitações, melhorar a comunicação e permitir um acompanhamento mais eficiente das ocorrências.”

## 2. Tecnologias utilizadas — 1min30s

**Pedro:**

“Para desenvolver o IFCM Cuida, utilizamos diferentes tecnologias.

No back-end, utilizamos Python com o framework Flask, responsável pelas rotas, regras de funcionamento, autenticação e comunicação com o banco de dados.

Para o banco de dados, utilizamos PostgreSQL por meio do Supabase, que armazena informações como usuários, categorias, ocorrências e histórico de atualizações. Também utilizamos SQLAlchemy para facilitar a comunicação entre a aplicação e o banco.

No front-end, utilizamos HTML, CSS, Bootstrap e templates Jinja, responsáveis pela estrutura e apresentação das páginas.

Para publicar a aplicação na nuvem, utilizamos a Vercel. Também implementamos autenticação, armazenamento de senhas com hash e controle de acesso por perfil.

A utilização do Supabase e da Vercel permitiu disponibilizar o sistema pela internet, sem depender da execução local em um computador.”

## 3. Demonstração da aplicação na nuvem — 4 minutos

**Arthur:**

“Agora vamos demonstrar o funcionamento do IFCM Cuida diretamente pela aplicação publicada na nuvem.”

### Etapa 1 — Acesso e autenticação

Abrir https://ifcmcuida.vercel.app.

“Na página inicial, podemos acessar o sistema com uma conta cadastrada ou realizar um novo cadastro. O sistema identifica os usuários por meio da autenticação e controla o acesso às funcionalidades. As senhas são armazenadas utilizando hash, em vez de texto puro.”

### Etapa 2 — Registro de ocorrência

Entrar com uma conta de demonstração de usuário comum.

“Depois de entrar, podemos registrar um problema informando categoria, local e descrição. Também podemos anexar uma fotografia para ajudar a identificar a ocorrência. Ao enviar o formulário, os dados são registrados no PostgreSQL hospedado no Supabase.”

### Etapa 3 — Consulta e acompanhamento

Abrir a área de ocorrências.

“Depois do cadastro, podemos consultar as ocorrências registradas, visualizar seus detalhes e acompanhar o andamento das solicitações. O sistema também permite utilizar filtros para localizar os registros.”

### Etapa 4 — Controle administrativo

Sair da conta comum, entrar com a conta administrativa e abrir https://ifcmcuida.vercel.app/gestao/.

“Além dos usuários comuns, o sistema possui um perfil administrativo com permissões específicas. Pelo painel de gestão, é possível acompanhar ocorrências, administrar categorias e atualizar o status dos problemas. Essas funcionalidades são restritas aos gestores.”

### Etapa 5 — Encerramento

“Com isso, demonstramos as principais funcionalidades do IFCM Cuida, desde o cadastro e a autenticação até o registro, consulta e gerenciamento das ocorrências.

O projeto foi publicado na nuvem e utiliza PostgreSQL para armazenar as informações. Nosso objetivo foi desenvolver uma solução prática que contribua para a organização e o acompanhamento dos problemas de infraestrutura da instituição.

Obrigado pela atenção!”

## Preparação para a apresentação

- [ ] Abrir a aplicação publicada e conferir se está acessível.
- [ ] Deixar pronta uma conta de demonstração de usuário comum.
- [ ] Deixar pronta uma conta administrativa separada para demonstração.
- [ ] Ter uma ocorrência de demonstração cadastrada.
- [ ] Ter uma fotografia de teste disponível para demonstrar o anexo.
- [ ] Conferir se os filtros, detalhes, histórico, categorias e alteração de status estão funcionando.
- [ ] Cronometrar a apresentação para não ultrapassar 7 minutos.
- [ ] Confirmar que o professor consegue abrir o repositório e o GitHub Projects.

## Cuidados com as contas de demonstração

Não publique senhas pessoais, chaves, tokens ou a URL de conexão do banco no repositório. Use contas próprias para demonstração, com dados fictícios e sem informações pessoais reais. A conta administrativa pessoal não deve ser divulgada como credencial pública.

## Observação técnica sobre as fotos

No deploy atual, os arquivos enviados são gravados em diretório temporário da Vercel. O envio e a visualização foram testados, mas isso não garante persistência após reinicializações ou novos deploys. A integração com armazenamento persistente (por exemplo, Supabase Storage) permanece como melhoria técnica posterior.
