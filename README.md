# Dashboard Vagas Trello

## Descrição

Este projeto é um dashboard que integra com o Trello para gerenciar vagas de emprego. Ele utiliza a API do Trello para criar, atualizar e visualizar cartões relacionados às vagas.

## Configuração

1. Obtenha a chave da API e o token do Trello seguindo as instruções na [documentação oficial do Trello](https://developer.atlassian.com/cloud/trello/guides/rest-api/api-introduction/).

2. Clone o repositório:

   ```bash
   git clone https://github.com/soluismsm/dashboard-vagas-trello
   ```

3. Crie um arquivo `.env` na raiz do projeto e adicione suas credenciais do Trello:

   ```env
   TRELLO_API_KEY=sua_chave_aqui
   TRELLO_TOKEN=seu_token_aqui
   TRELLO_BOARD_ID=id_do_seu_quadro_aqui
   ```
