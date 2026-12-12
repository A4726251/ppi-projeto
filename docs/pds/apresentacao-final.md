# Apresentação final — IFCM Cuida

**Duração total:** 7 minutos  
**Aplicação publicada:** https://ifcmcuida.vercel.app  
**Repositório:** https://github.com/A4726251/ppi-projeto  
**GitHub Projects:** https://github.com/users/A4726251/projects/1

Roteiro organizado conforme os três critérios da atividade: contexto do projeto, tecnologias utilizadas e demonstração da aplicação na nuvem. A apresentação será realizada individualmente por Alysson, responsável por todo o desenvolvimento do projeto.

## Distribuição do tempo

| Parte | Responsável | Tempo |
|---|---|---:|
| Contexto: problema, público-alvo e solução | Alysson | 1min30s |
| Tecnologias utilizadas | Alysson | 1min30s |
| Demonstração da aplicação e encerramento | Alysson | 4min |
| **Total** | **Alysson** | **7 minutos** |

## 1. Contexto do projeto — 1min30s

**Alysson:**

“Nosso projeto se chama IFCM Cuida. Ele foi desenvolvido para facilitar o registro, a organização e o acompanhamento de problemas relacionados à infraestrutura da instituição.

Problemas como falhas elétricas, vazamentos, equipamentos danificados e questões de limpeza precisam ser comunicados aos responsáveis. Quando essas informações ficam dispersas ou são transmitidas informalmente, pode ser mais difícil acompanhar as solicitações e saber quais ainda precisam de atenção.

O público-alvo é formado por alunos, professores e funcionários que identificam problemas na instituição, além dos gestores responsáveis por acompanhar e administrar as solicitações.

Nossa solução é uma aplicação web na qual o usuário pode registrar um problema, informar sua categoria, localização e descrição e anexar uma fotografia. Depois, é possível acompanhar o andamento da solicitação. A proposta é centralizar essas informações e facilitar a comunicação entre a comunidade escolar e a gestão.”

## 2. Tecnologias utilizadas — 1min30s

**Alysson:**

“No desenvolvimento do IFCM Cuida, utilizamos Python com o framework Flask no back-end. O Flask organiza as rotas, processa os formulários, aplica as regras do sistema e controla a autenticação.

Utilizamos PostgreSQL, hospedado no Supabase, como banco de dados. Nele ficam armazenados os usuários, as categorias, as ocorrências e o histórico de alterações. Para conectar a aplicação ao banco, utilizamos SQLAlchemy.

No front-end, utilizamos HTML, CSS, Bootstrap e Jinja para construir e organizar as páginas.

Também utilizamos a Vercel para hospedar a aplicação na nuvem e o Supabase Storage para armazenar as fotografias das ocorrências. O Storage é um serviço separado do banco de dados: o banco guarda a referência do arquivo, enquanto a imagem fica no bucket privado.

Além disso, implementamos autenticação, armazenamento de senhas com hash e controle de permissões por perfil. Essas tecnologias permitiram construir uma aplicação acessível pela internet, com armazenamento de dados e arquivos em serviços de nuvem.”

## 3. Demonstração da aplicação na nuvem — 4 minutos

**Alysson:**

“Agora vamos demonstrar o funcionamento do IFCM Cuida diretamente na aplicação publicada na nuvem.”

### Etapa 1 — Acesso e autenticação

Abrir https://ifcmcuida.vercel.app.

“Esta é a tela de acesso da aplicação. O usuário pode entrar com uma conta cadastrada ou realizar seu cadastro. O sistema autentica o usuário e identifica seu perfil. As senhas são armazenadas com hash, não em texto puro.”

### Etapa 2 — Registro de ocorrência

Entrar com uma conta de usuário comum e abrir o formulário de registro.

“Aqui podemos registrar um problema. Informamos o título, a categoria, o local e a descrição. Também podemos anexar uma fotografia para ajudar a identificar a situação. Quando enviamos o formulário, os dados da ocorrência são gravados no PostgreSQL, enquanto a fotografia é enviada ao bucket privado do Supabase Storage.”

**Demonstração:** preencher e registrar uma ocorrência de teste. Mostrar a mensagem de confirmação e, se o envio estiver funcionando, a foto na página de detalhes.

### Etapa 3 — Consulta e acompanhamento

Abrir a listagem e depois os detalhes de uma ocorrência.

“Na listagem, podemos consultar os problemas registrados e utilizar filtros para localizar ocorrências por categoria, status ou local. Ao abrir uma solicitação, vemos sua descrição, fotografia e histórico de atualizações. Cada mudança de status pode ser registrada no histórico, permitindo acompanhar o andamento do problema.”

### Etapa 4 — Área administrativa e controle de acesso

Sair da conta comum, entrar com a conta administrativa e abrir https://ifcmcuida.vercel.app/gestao/.

“O sistema possui também um perfil administrativo. O gestor pode acompanhar as solicitações, alterar status e prioridade e gerenciar as categorias. Essas operações são protegidas por controle de acesso, então uma conta comum não pode executar ações exclusivas da administração.

Também implementamos uma regra para os problemas arquivados: eles deixam de aparecer para os usuários comuns, mas continuam disponíveis para a conta administrativa. Os registros não são apagados do banco de dados.”

**Demonstração:** mostrar a área de gestão, alterar o status de uma ocorrência de teste e, se houver um registro arquivado, mostrar que ele aparece para o administrador e não para o usuário comum.

### Encerramento

“Com isso, demonstramos o fluxo principal do IFCM Cuida: autenticação, registro de ocorrências, armazenamento de informações e fotografias, consulta e acompanhamento, além das funcionalidades administrativas.

A aplicação está publicada na nuvem e utiliza serviços separados para o banco de dados e para o armazenamento das imagens. Nosso objetivo é oferecer uma forma mais organizada de comunicar e acompanhar problemas de infraestrutura na instituição.

Obrigado pela atenção!”

## Preparação antes da apresentação

- [ ] Abrir https://ifcmcuida.vercel.app e confirmar que a aplicação está acessível.
- [ ] Conferir se o último deployment da Vercel está como **Ready**.
- [ ] Testar o cadastro e o login com uma conta de demonstração.
- [ ] Testar o acesso administrativo com uma conta separada.
- [ ] Preparar uma ocorrência de teste com dados fictícios.
- [ ] Confirmar que o envio e a visualização da fotografia funcionam pelo Supabase Storage.
- [ ] Preparar uma ocorrência arquivada para demonstrar a diferença de acesso entre aluno e administrador.
- [ ] Conferir filtros, detalhes, histórico, categorias e alteração de status.
- [ ] Cronometrar a apresentação para respeitar os 7 minutos.
- [ ] Confirmar que o professor (@leosilva) consegue acessar o repositório e o GitHub Projects.

## Envio e segurança

Os materiais podem ser disponibilizados no repositório do GitHub ou na tarefa da disciplina no Google Sala de Aula, conforme a orientação do professor. O acesso ao repositório e ao GitHub Projects deve ser conferido separadamente.

As credenciais públicas das contas de demonstração (administrador e usuário comum) estão documentadas na seção **Contas de demonstração da aplicação publicada** do README principal. Utilize exclusivamente essas contas durante a apresentação. Não divulgue chaves secretas, tokens, senhas pessoais ou a URL de conexão do banco.

## Observação sobre as fotografias

A aplicação foi preparada para enviar as novas fotografias ao bucket privado `ifcm-cuida-fotos` no Supabase Storage e gerar links temporários para visualização. Antes da apresentação, é necessário confirmar que o envio e a visualização estão funcionando no ambiente publicado. Fotografias antigas que estavam apenas no diretório temporário da Vercel não são transferidas automaticamente para o Storage; se os arquivos originais não estiverem mais disponíveis, será necessário anexá-los novamente.
