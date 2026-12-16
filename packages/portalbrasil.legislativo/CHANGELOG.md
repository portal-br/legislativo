# Mudanças

<!-- towncrier release notes start -->

## 4.0.0a8 (2026-12-16)


### Correção de Bug

- Desabilita a validação do CMFEditions que impede o versionamento de Arquivos e Imagens maiores que 25 MiB, que fazia qualquer edição, inclusive só renomear, falhar com `FileTooLargeToVersionError`. Sites novos têm a validação desabilitada na instalação, e os sites existentes recebem o ajuste no passo de atualização para 20261202001. @ericof [#31](https://github.com/portal-br/legislativo/issues/31) [#31](https://github.com/portal-br/legislativo/issues/31)


### Interno

- Move o pacote Python para `packages/portalbrasil.legislativo`, no layout do repoplone 2.x; a aplicação `backend` passa a instalá-lo a partir dali. @ericof [#33](https://github.com/portal-br/legislativo/issues/33)
- Atualiza o Plone para 6.2.4. O passo de atualização 20261215001 aplica os passos pendentes do perfil do núcleo do Plone nos sites que o registram. @ericof [#34](https://github.com/portal-br/legislativo/issues/34)

## 4.0.0a7 (2026-11-13)


### Interno

- Atualiza o `sc-voltolighttheme` para 1.0.0a16. A versão não muda o perfil do tema, então não há passo de atualização. @ericof [#23](https://github.com/portal-br/legislativo/issues/23)
- Atualiza as dependências do backend: `plone.formblock` 1.0.0a4, `plone.exportimport` 2.3.0, `psycopg2` 2.9.13, `relstorage` 4.3.0 e `zeo` 6.2. A versão do perfil base sobe para 20261113001 com um passo nulo, que faz a migração rodar a lista de add-ons. @ericof [#29](https://github.com/portal-br/legislativo/issues/29)

## 4.0.0a6 (2026-11-11)


### Interno

- Atualiza `plonegovbr.brfields` para 1.0.0b1, que valida CEP, CNPJ, CPF e telefone com a biblioteca `brutils`. @ericof [#19](https://github.com/portal-br/legislativo/issues/19)
- Atualiza o `plonegovbr.socialmedia` para 3.1.0. @ericof [#21](https://github.com/portal-br/legislativo/issues/21)
- Atualiza o Plone para 6.2.3 e o `sc-voltolighttheme` para 1.0.0a15, e as versões fixadas pelas restrições do backend. Adiciona o passo de atualização 20261111001, que executa nos sites existentes os passos pendentes do perfil do Plone (quando o site registra a versão), do `plone.app.querystring`, do `plone.restapi`, do `plone.volto` e do `sc.voltolighttheme`, e passa a ler as versões dos pacotes com `importlib.metadata`, no lugar do `pkg_resources`, que o `setuptools` 84 deixou de fornecer. @ericof [#24](https://github.com/portal-br/legislativo/issues/24)

## 4.0.0a5 (2026-10-21)


### Correção de Bug

- Atualiza o `sc-voltolighttheme` para 1.0.0a12: os formulários de tema, cabeçalho e rodapé e os perfis de instalação passam a aparecer em português. @ericof [#16](https://github.com/portal-br/legislativo/issues/16)
- A atualização do site (`@upgrade` ou `@@plone-upgrade`) passa a executar os passos de upgrade do `sc-voltolighttheme`, do `plonegovbr.socialmedia`, do `plone.formblock` e do próprio Portal Modelo; antes, só os add-ons do núcleo do Plone eram atualizados. @ericof 

## 4.0.0a4 (2026-10-06)


### Breaking

- Atualiza para Plone 6.2.2 e Python 3.14, troca `collective.volto.formsupport` por `plone.formblock` e adota o tema `sc-voltolighttheme`. @ericof 
- Remove a dependência de `portalbrasil.core`: a distribuição `portalmodelo`, a criação de sites, os serviços `@sites` e `@system` e a ferramenta de migração passam a fazer parte do pacote. @ericof 


### Funcionalidade

- Adiciona o tipo de conteúdo Galeria, para publicar galerias de fotos. @ericof 
- Atualiza o conteúdo base, importado em todo site novo, e o conteúdo de exemplo. Adiciona o alvo `update-base-content` para exportar o conteúdo base. @ericof 
- Define as cores do tema padrão do Portal Modelo: verde, azul e amarelo da bandeira, com a fonte Inter. @ericof 
- Usa o `simple_publication_workflow` como fluxo de trabalho padrão; arquivos e imagens ficam sem fluxo de trabalho. @ericof 


### Correção de Bug

- Corrige o nome do domínio dos catálogos de tradução para `portalbrasil.legislativo` e completa a tradução para português do Brasil. @ericof 


### Interno

- Remove o `__init__.py` do namespace `portalbrasil`, que passa a ser um namespace implícito (PEP 420). @ericof 
- Reorganiza a instalação nos perfis `base`, `cmfdependencies` e `default`: o conteúdo básico do site é importado pelo perfil `default` e o conteúdo de exemplo, pela distribuição. @ericof 
- Verifica os tipos com mypy em modo estrito no `make lint` e na integração contínua. @ericof 


### Teste

- Reescreve a suíte de testes do backend com pytest e `pytest-plone`, cobrindo a criação do site, os tipos de conteúdo, o fluxo de trabalho e os serviços. @ericof
