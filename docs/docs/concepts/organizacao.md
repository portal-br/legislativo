---
myst:
  html_meta:
    "description": "Como o repositório do Portal Modelo está organizado"
    "property=og:description": "Como o repositório do Portal Modelo está organizado"
    "property=og:title": "Organização do projeto"
    "keywords": "Plone, Volto, PortalBrasil: Legislativo, organização"
---

# Organização do projeto

O repositório reúne o backend, o frontend, a documentação e os arquivos de implantação do Portal Modelo.

`backend/`
:   Aplicação Plone: o projeto `project`, com as dependências, as restrições de versão e a imagem do backend. Instala o pacote `portalbrasil.legislativo`.

`frontend/`
:   Aplicação Volto: a configuração de pacotes do pnpm, o Volto em `core`, os testes de aceitação com Playwright e a imagem do frontend. Instala o add-on `@portalbrasil/legislativo`.

`packages/portalbrasil.legislativo/`
:   Pacote Python `portalbrasil.legislativo`: distribuição, perfis, serviços da API e testes.

`packages/legislativo/`
:   Add-on do Volto `@portalbrasil/legislativo`: configuração do site e componentes próprios, como a visão de arquivo com o visualizador de PDF.

`docs/`
:   Esta documentação.

`docker-compose*.yml`
:   Stacks do Docker Compose para demonstração, produção e desenvolvimento.

## Tema

O visual vem do tema [`sc-volto-light-theme`](https://github.com/simplesconsultoria/sc-volto-light-theme), construído sobre o Volto Light Theme.
Cabeçalho, rodapé, menu e seletor de tema são configurados pelos behaviors do site, sem componentes próprios no add-on.
