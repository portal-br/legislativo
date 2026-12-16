# Mudanças

<!-- towncrier release notes start -->
## 4.0.0a8 (2026-12-16)

### portalbrasil.legislativo


#### Correção de Bug

- Desabilita a validação do CMFEditions que impede o versionamento de Arquivos e Imagens maiores que 25 MiB, que fazia qualquer edição, inclusive só renomear, falhar com `FileTooLargeToVersionError`. Sites novos têm a validação desabilitada na instalação, e os sites existentes recebem o ajuste no passo de atualização para 20261202001. @ericof [#31](https://github.com/portal-br/legislativo/issues/31) [#31](https://github.com/portal-br/legislativo/issues/31)


#### Interno

- Move o pacote Python para `packages/portalbrasil.legislativo`, no layout do repoplone 2.x; a aplicação `backend` passa a instalá-lo a partir dali. @ericof [#33](https://github.com/portal-br/legislativo/issues/33)
- Atualiza o Plone para 6.2.4. O passo de atualização 20261215001 aplica os passos pendentes do perfil do núcleo do Plone nos sites que o registram. @ericof [#34](https://github.com/portal-br/legislativo/issues/34)

### @portalbrasil/legislativo

#### Interno

- Move o add-on do Volto para `packages/legislativo`, no layout do repoplone 2.x. @ericof [#33](https://github.com/portal-br/legislativo/issues/33)
- Atualiza o Volto para 19.8.3. @ericof [#35](https://github.com/portal-br/legislativo/issues/35)

### Projeto


#### Correção de Bug

- Remove o `corepack use` do `Dockerfile` do frontend: ele rodava `pnpm install` de novo na imagem final e quase dobrava o tamanho da imagem. @ericof [#37](https://github.com/portal-br/legislativo/issues/37)


#### Interno

- Converte o repositório para o layout do repoplone 2.x: os add-ons passam a viver em `packages/`, e `backend/` e `frontend/` viram as aplicações que os instalam e constroem as imagens, a partir da raiz do repositório. @ericof [#33](https://github.com/portal-br/legislativo/issues/33)
- Substitui os testes de aceitação do Cypress por Playwright, em `frontend/acceptance`, e atualiza o workspace do frontend para o novo layout. @ericof [#35](https://github.com/portal-br/legislativo/issues/35)
- A documentação passa a usar o ambiente virtual na raiz do repositório: suas dependências viram o grupo `docs` do `backend/pyproject.toml`, instalado por padrão, e `docs/pyproject.toml` e `docs/uv.lock` são removidos. @ericof 


#### Teste

- Roda os testes de aceitação com Playwright no CI, contra o backend de aceitação do próprio projeto. @ericof [#33](https://github.com/portal-br/legislativo/issues/33)
## 4.0.0a7 (2026-11-13)

### portalbrasil.legislativo


#### Interno

- Atualiza o `sc-voltolighttheme` para 1.0.0a16. A versão não muda o perfil do tema, então não há passo de atualização. @ericof [#23](https://github.com/portal-br/legislativo/issues/23)
- Atualiza as dependências do portalbrasil.legislativo: `plone.formblock` 1.0.0a4, `plone.exportimport` 2.3.0, `psycopg2` 2.9.13, `relstorage` 4.3.0 e `zeo` 6.2. A versão do perfil base sobe para 20261113001 com um passo nulo, que faz a migração rodar a lista de add-ons. @ericof [#29](https://github.com/portal-br/legislativo/issues/29)



### @portalbrasil/legislativo

#### Funcionalidade

- Adiciona ao bloco Múltiplos botões a documentação do endpoint `@blocks-schema` do Volto, com os dados que o bloco guarda e um exemplo completo em JSON. @ericof [#26](https://github.com/portal-br/legislativo/issues/26)

#### Interno

- Atualiza o `@simplesconsultoria/volto-light-theme` para 1.0.0-alpha.16, que deixa as cores dos ícones de redes sociais apenas no cabeçalho, no menu de ferramentas do celular e no rodapé. @ericof [#23](https://github.com/portal-br/legislativo/issues/23)
- Atualiza `@plone-collective/volto-image-editor` para 1.3.0, `@kitconcept/volto-iframe-block` para 2.5.0 e `@plone/volto-form-block` para 1.0.0-alpha.4. @ericof [#29](https://github.com/portal-br/legislativo/issues/29)



### Projeto

No significant changes.




## 4.0.0a6 (2026-11-11)

### portalbrasil.legislativo


#### Interno

- Atualiza `plonegovbr.brfields` para 1.0.0b1, que valida CEP, CNPJ, CPF e telefone com a biblioteca `brutils`. @ericof [#19](https://github.com/portal-br/legislativo/issues/19)
- Atualiza o `plonegovbr.socialmedia` para 3.1.0. @ericof [#21](https://github.com/portal-br/legislativo/issues/21)
- Atualiza o Plone para 6.2.3 e o `sc-voltolighttheme` para 1.0.0a15, e as versões fixadas pelas restrições do portalbrasil.legislativo. Adiciona o passo de atualização 20261111001, que executa nos sites existentes os passos pendentes do perfil do Plone (quando o site registra a versão), do `plone.app.querystring`, do `plone.restapi`, do `plone.volto` e do `sc.voltolighttheme`, e passa a ler as versões dos pacotes com `importlib.metadata`, no lugar do `pkg_resources`, que o `setuptools` 84 deixou de fornecer. @ericof [#24](https://github.com/portal-br/legislativo/issues/24)



### @portalbrasil/legislativo

#### Interno

- Atualiza `@plonegovbr/volto-brwidgets` para 1.0.0-beta.1, com os widgets de CEP, CNPJ, CPF e telefone validados pela biblioteca `@brazilian-utils/brazilian-utils`. @ericof [#19](https://github.com/portal-br/legislativo/issues/19)
- Atualiza o Volto para 19.7.0 e o `@simplesconsultoria/volto-light-theme` para 1.0.0-alpha.15. O webpack passa a seguir a versão do catálogo do Volto, para que o Storybook use a mesma versão da aplicação. @ericof [#24](https://github.com/portal-br/legislativo/issues/24)



### Projeto

No significant changes.




## 4.0.0a5 (2026-10-21)

### portalbrasil.legislativo


#### Correção de Bug

- Atualiza o `sc-voltolighttheme` para 1.0.0a12: os formulários de tema, cabeçalho e rodapé e os perfis de instalação passam a aparecer em português. @ericof [#16](https://github.com/portal-br/legislativo/issues/16)
- A atualização do site (`@upgrade` ou `@@plone-upgrade`) passa a executar os passos de upgrade do `sc-voltolighttheme`, do `plonegovbr.socialmedia`, do `plone.formblock` e do próprio Portal Modelo; antes, só os add-ons do núcleo do Plone eram atualizados. @ericof



### @portalbrasil/legislativo

#### Correção de Bug

- Atualiza o `@simplesconsultoria/volto-light-theme` para 1.0.0-alpha.12: os blocos Grade personalizada, Hero e Metadados do evento passam a aparecer em português. @ericof [#16](https://github.com/portal-br/legislativo/issues/16)
- Atualiza o Volto para 19.5.1. Um navegador em inglês que visita o portal passa a ver a página renderizada em português desde o servidor. @ericof [#17](https://github.com/portal-br/legislativo/issues/17)

#### Teste

- Testa a configuração das visões por tipo de conteúdo. @ericof



### Projeto

No significant changes.




## 4.0.0a4 (2026-10-06)

### portalbrasil.legislativo


#### Breaking

- Atualiza para Plone 6.2.2 e Python 3.14, troca `collective.volto.formsupport` por `plone.formblock` e adota o tema `sc-voltolighttheme`. @ericof
- Remove a dependência de `portalbrasil.core`: a distribuição `portalmodelo`, a criação de sites, os serviços `@sites` e `@system` e a ferramenta de migração passam a fazer parte do pacote. @ericof


#### Funcionalidade

- Adiciona o tipo de conteúdo Galeria, para publicar galerias de fotos. @ericof
- Atualiza o conteúdo base, importado em todo site novo, e o conteúdo de exemplo. Adiciona o alvo `update-base-content` para exportar o conteúdo base. @ericof
- Define as cores do tema padrão do Portal Modelo: verde, azul e amarelo da bandeira, com a fonte Inter. @ericof
- Usa o `simple_publication_workflow` como fluxo de trabalho padrão; arquivos e imagens ficam sem fluxo de trabalho. @ericof


#### Correção de Bug

- Corrige o nome do domínio dos catálogos de tradução para `portalbrasil.legislativo` e completa a tradução para português do Brasil. @ericof


#### Interno

- Remove o `__init__.py` do namespace `portalbrasil`, que passa a ser um namespace implícito (PEP 420). @ericof
- Reorganiza a instalação nos perfis `base`, `cmfdependencies` e `default`: o conteúdo básico do site é importado pelo perfil `default` e o conteúdo de exemplo, pela distribuição. @ericof
- Verifica os tipos com mypy em modo estrito no `make lint` e na integração contínua. @ericof


#### Teste

- Reescreve a suíte de testes do portalbrasil.legislativo com pytest e `pytest-plone`, cobrindo a criação do site, os tipos de conteúdo, o fluxo de trabalho e os serviços. @ericof



### @portalbrasil/legislativo

#### Breaking

- Troca `@portalbrasil/core` pelo tema `@simplesconsultoria/volto-light-theme` e `volto-form-block` por `@plone/volto-form-block`, sobre o Volto 19.3.0 com pnpm 10. @ericof

#### Funcionalidade

- Adiciona o bloco Iframe, para incorporar páginas de outros sistemas. @ericof
- Adiciona o bloco Múltiplos botões, com links exibidos como botões, cards ou imagens. @ericof
- Links para arquivos em listagens e teasers abrem a página do arquivo, que exibe PDFs no navegador, em vez de baixar o arquivo. @ericof
- Notícias e galerias novas começam com blocos prontos: notícias com a imagem principal, galerias com a listagem das próprias imagens. @ericof

#### Interno

- Migra o pacote para TypeScript em modo estrito, com testes em Vitest e checagem de tipos no `make lint`. O visualizador de PDF da visão de arquivo e a ativação do VLibras passam a ser implementados no próprio pacote. @ericof

#### Teste

- Testa as funcionalidades que o tema entrega ao Portal Modelo: bloco de imagem principal, variações de listagem e temas de bloco. @ericof



### Projeto


#### Funcionalidade

- Adiciona o alvo `portalbrasil.legislativo-update-base-content`, que exporta o conteúdo do site para o conteúdo base do pacote. @ericof
- Publica a documentação e o Storybook no GitHub Pages: a documentação na raiz do site e o Storybook em `/storybook`. @ericof


#### Correção de Bug

- Corrige a stack local do Docker Compose: `make stack-start`, `make stack-create-site` e `make acceptance-images-build` passam a versão do Python para o build do portalbrasil.legislativo, e `make stack-rm` remove o volume da stack. @ericof


#### Interno

- Regenera a estrutura do projeto a partir do template `project` do cookieplone, com a integração contínua nos workflows do `plone/meta@2.x` e o `dependabot.yml` em `.github/`. @ericof


#### Documentação

- Reescreve a documentação em português do Brasil: tutorial de instalação, guias para criar um site, subir a demonstração com Docker Compose e adicionar formulários, referência de tipos de conteúdo, variáveis de ambiente e alvos do Makefile, e conceitos sobre a distribuição e a organização do projeto. O Vale passa a verificar a ortografia em português do Brasil. @ericof



## 4.0.0a3 (2025-06-05)

### portalbrasil.legislativo


#### Funcionalidade

- Adiciona o comportamento de título de navegação a todos os tipos de conteúdo. @ericof [#9](https://github.com/portal-br/legislativo/issues/9)
- Atualiza portalbrasil.core para versão 1.0.0a8. @ericof


#### Documentação

- Atualiza conteúdo de exemplo. @ericof



### @portalbrasil/legislativo


#### Funcionalidade

- Visualizador de PDF na visão padrão de arquivo. @ericof [#12](https://github.com/portal-br/legislativo/issue/12)
- Atualiza @portalbrasil/core para versão 1.0.0-alpha.8. @ericof


#### Correção de Bug

- Corrige exibição do menu expandido. @ericof [#11](https://github.com/portal-br/legislativo/issue/11)



### Projeto


#### Correção de Bug

- Corrige versão do PM no docker-compose-demo.yml @ericof [#10](https://github.com/portal-br/legislativo/issue/10)



## 4.0.0a2 (2025-06-02)

### portalbrasil.legislativo


#### Funcionalidade

- Atualiza conteúdo de exemplo do Portal Modelo. @ericof


#### Interno

- Atualiza portalbrasil.core para versão 1.0.0a7. @ericof



### @portalbrasil/legislativo


#### Interno

- Atualiza .eslintrc.js e tsconfig.json para mapearem o código desse pacote como @portalbrasil/legislativo. @ericof
- Atualiza @plone/volto para versão 18.22.0. @ericof
- Atualiza @portalbrasil/core para versão 1.0.0-alpha.7. @ericof



### Projeto


#### Funcionalidade

- Suporta o uso de variáveis de ambiente nos arquivos Docker compose. @ericof


#### Interno

- GHA: Uso de workflows compartilhados em plone/meta. @ericof


#### Documentação

- Atualiza o arquivo README.md. @ericof



## 4.0.0a1 (2025-04-09)

### portalbrasil.legislativo


#### Funcionalidade

- Adiciona dependência do collective.volto.formsupport @ericof [#1](https://github.com/portal-br/legislativo/issues/1)
- Cria conteúdo de exemplo @rbenevid [#3](https://github.com/portal-br/legislativo/issues/3)
- Atualiza portalbrasil.core para versão 1.0.0a5 @ericof [#7](https://github.com/portal-br/legislativo/issues/7)
- Adiciona dependência do portalbrasil.core @plonegovbr
- Primeira versão do Portal Modelo @plonegovbr


#### Correção de Bug

- Corrige o formulário de criação de um novo site @ericof [#2](https://github.com/portal-br/legislativo/issues/2)



### @portalbrasil/legislativo


#### Funcionalidade

- Adiciona dependência do volto-form-support @ericof [#1](https://github.com/portal-br/legislativo/issue/1)
- Atualiza @portalbrasil/core para versão 1.0.0-alpha.5 @ericof [#7](https://github.com/portal-br/legislativo/issue/7)
- Adiciona dependência do @portalbrasil/core @plonegovbr
- Primeira versão do Portal Modelo@plonegovbr



### Projeto


#### Interno

- Corrige build da stack local @ericof
- GHA: Adiciona workflow para changelog @ericof
- GHA: Adiciona workflow para release de imagens após criação de novas tags @ericof
- Implementa log na raiz do projeto @ericof
