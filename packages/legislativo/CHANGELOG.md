# Mudanças

<!-- towncrier release notes start -->

## 4.0.0-alpha.8 (2026-12-16)

### Interno

- Move o add-on do Volto para `packages/legislativo`, no layout do repoplone 2.x. @ericof [#33](https://github.com/portal-br/legislativo/issues/33)
- Atualiza o Volto para 19.8.3. @ericof [#35](https://github.com/portal-br/legislativo/issues/35)

## 4.0.0-alpha.7 (2026-11-13)

### Funcionalidade

- Adiciona ao bloco Múltiplos botões a documentação do endpoint `@blocks-schema` do Volto, com os dados que o bloco guarda e um exemplo completo em JSON. @ericof [#26](https://github.com/portal-br/legislativo/issues/26)

### Interno

- Atualiza o `@simplesconsultoria/volto-light-theme` para 1.0.0-alpha.16, que deixa as cores dos ícones de redes sociais apenas no cabeçalho, no menu de ferramentas do celular e no rodapé. @ericof [#23](https://github.com/portal-br/legislativo/issues/23)
- Atualiza `@plone-collective/volto-image-editor` para 1.3.0, `@kitconcept/volto-iframe-block` para 2.5.0 e `@plone/volto-form-block` para 1.0.0-alpha.4. @ericof [#29](https://github.com/portal-br/legislativo/issues/29)

## 4.0.0-alpha.6 (2026-11-11)

### Interno

- Atualiza `@plonegovbr/volto-brwidgets` para 1.0.0-beta.1, com os widgets de CEP, CNPJ, CPF e telefone validados pela biblioteca `@brazilian-utils/brazilian-utils`. @ericof [#19](https://github.com/portal-br/legislativo/issues/19)
- Atualiza o Volto para 19.7.0 e o `@simplesconsultoria/volto-light-theme` para 1.0.0-alpha.15. O webpack passa a seguir a versão do catálogo do Volto, para que o Storybook use a mesma versão da aplicação. @ericof [#24](https://github.com/portal-br/legislativo/issues/24)

## 4.0.0-alpha.5 (2026-10-21)

### Correção de Bug

- Atualiza o `@simplesconsultoria/volto-light-theme` para 1.0.0-alpha.12: os blocos Grade personalizada, Hero e Metadados do evento passam a aparecer em português. @ericof [#16](https://github.com/portal-br/legislativo/issues/16)
- Atualiza o Volto para 19.5.1. Um navegador em inglês que visita o portal passa a ver a página renderizada em português desde o servidor. @ericof [#17](https://github.com/portal-br/legislativo/issues/17)

### Teste

- Testa a configuração das visões por tipo de conteúdo. @ericof 

## 4.0.0-alpha.4 (2026-10-06)

### Breaking

- Troca `@portalbrasil/core` pelo tema `@simplesconsultoria/volto-light-theme` e `volto-form-block` por `@plone/volto-form-block`, sobre o Volto 19.3.0 com pnpm 10. @ericof 

### Funcionalidade

- Adiciona o bloco Iframe, para incorporar páginas de outros sistemas. @ericof 
- Adiciona o bloco Múltiplos botões, com links exibidos como botões, cards ou imagens. @ericof 
- Links para arquivos em listagens e teasers abrem a página do arquivo, que exibe PDFs no navegador, em vez de baixar o arquivo. @ericof 
- Notícias e galerias novas começam com blocos prontos: notícias com a imagem principal, galerias com a listagem das próprias imagens. @ericof 

### Interno

- Migra o pacote para TypeScript em modo estrito, com testes em Vitest e checagem de tipos no `make lint`. O visualizador de PDF da visão de arquivo e a ativação do VLibras passam a ser implementados no próprio pacote. @ericof 

### Teste

- Testa as funcionalidades que o tema entrega ao Portal Modelo: bloco de imagem principal, variações de listagem e temas de bloco. @ericof 

## 4.0.0-alpha.3 (2025-06-05)


### Funcionalidade

- Visualizador de PDF na visão padrão de arquivo. @ericof [#12](https://github.com/portal-br/legislativo/issue/12)
- Atualiza @portalbrasil/core para versão 1.0.0-alpha.8. @ericof 


### Correção de Bug

- Corrige exibição do menu expandido. @ericof [#11](https://github.com/portal-br/legislativo/issue/11)

## 4.0.0-alpha.2 (2025-06-02)


### Interno

- Atualiza .eslintrc.js e tsconfig.json para mapearem o código desse pacote como @portalbrasil/legislativo. @ericof 
- Atualiza @plone/volto para versão 18.22.0. @ericof 
- Atualiza @portalbrasil/core para versão 1.0.0-alpha.7. @ericof 

## 4.0.0-alpha.1 (2025-04-09)


### Funcionalidade

- Adiciona dependência do volto-form-support @ericof [#1](https://github.com/portal-br/legislativo/issue/1)
- Atualiza @portalbrasil/core para versão 1.0.0-alpha.5 @ericof [#7](https://github.com/portal-br/legislativo/issue/7)
- Adiciona dependência do @portalbrasil/core @plonegovbr 
- Primeira versão do Portal Modelo@plonegovbr
