# Lista 11 - Revisao

Universidade Positivo — Prof. Rhafael Freitas da Costa

1. Escreva um programa que realize o espelhamento horizontal dos elementos de uma matriz quadrada.
   - Use uma constante para determinar o tamanho da matriz (4x4).
   - Crie uma função chamada `preencher_matriz` para preencher a matriz original com números inteiros inseridos pelo usuário;
   - Crie uma função chamada `espelhar_matriz` que recebe a matriz preenchida por parâmetro e retorna uma nova matriz. Nesta nova matriz, a ordem dos elementos de cada linha deve ser invertida.
   - Exiba a matriz resultante de forma organizada no terminal.

2. Desenvolva um programa para gerenciar e atualizar os preços do cardápio de uma lanchonete.
   - Crie uma lista com 4 produtos de uma lanchonete. Cada produto deve ser um dicionário com as chaves: `nome` e `preco`.
   - Crie uma função chamada `aplicar_reajuste` que recebe a lista de produtos e uma porcentagem de aumento (ex: 10 para 10%). A função deve percorrer a lista e atualizar diretamente o preço de cada produto dentro do dicionário.
   - No fluxo principal, exiba o cardápio antes e depois do reajuste.

3. Desenvolva um sistema para um banco de dados hospitalar que localize doadores de sangue cadastrados.
   - No fluxo principal, inicialize uma lista chamada `doadores`. Cada doador deve ser representado por um dicionário contendo as chaves: `nome` e `tipo_sanguineo` (ex: "A+", "O-", "B+");
   - Crie uma função chamada `buscar_doadores` que recebe a lista de pessoas e uma string correspondente ao tipo sanguíneo que o hospital está precisando. A função deve imprimir o nome de todas as pessoas que possuem aquele tipo sanguíneo exato. Se ninguém for encontrado, mostre uma mensagem informando.

4. Escreva um programa para validar se o tamanho da bagagem de mão de um passageiro está de acordo com as regras de cabine de uma companhia aérea.
   - Crie uma função chamada `calcular_volume` que recebe três valores por parâmetro: largura, altura e comprimento. A função deve retornar o volume (Largura x Altura x Comprimento).
   - Crie uma função chamada `verificar_bagagem` que solicita ao usuário as 3 dimensões de uma mala. Ela deve chamar a função `calcular_volume` e, caso o volume seja maior que 50 litros (ou 50.000 cm3), exibir o aviso: "Bagagem excede o limite permitido e deve ser despachada". Caso contrário, exibir: "Bagagem liberada para cabine".
   - No fluxo principal do programa, faça apenas a chamada da função `verificar_bagagem`.

5. Desenvolva um programa para monitorar os tempos de uma sessão de treinos livres em uma corrida de Kart.
   - Use uma constante para definir o número de competidores participantes (4 pilotos);
   - Crie uma lista chamada `grid_corrida` para armazenar os competidores. Cada competidor deve ser um dicionário contendo as chaves: `nome` e `tempo_volta`;
   - Crie uma função chamada `preencher_grid` que recebe a lista por parâmetro e cadastre os nomes e tempos de cada piloto com dados inseridos pelo usuário;
   - Crie uma função chamada `encontrar_campeao` que recebe a lista preenchida por parâmetro, varre todos os registros e encontra o piloto que obteve o menor tempo de volta (o vencedor), e devolve o piloto;
   - No fluxo principal do programa, coordene a criação da lista e a chamada sequencial das duas funções criadas, bem como a exibição do vencedor.
