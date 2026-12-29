# Metadados de PDFs: revisão de 29/12/2026

Candidato para revisão: 29 arquivos existentes, com 1.775 páginas preservadas. [Relação de títulos e hashes antes/depois](PDF-METADADOS-2026-12-29.csv).

- Títulos internos corrigidos, inclusive nos metadados XMP quando presentes. Coautoria de “A veste-de-luz do novo homem” alinhada à folha de rosto.
- Mesma diagramação, páginas, fontes e imagens. Sem OCR, recomposição, modernização do texto ou remoção de restrições.
- Compactação conservadora quando a comparação dos objetos confirmou preservação; nos demais, atualização incremental dos metadados. Redução líquida de apenas 23.509 bytes: não se trata de nova diagramação ou edição acessível.
- Nomes e URLs mantidos. O prefixo dos nomes representa o arquivo original, não o hash do PDF corrigido. Catálogo, HTML, sitemaps e demais mídias não mudam.
- Cópias verificadas por comparação de objetos/streams, títulos, páginas e permissões; pacote e arquivos aplicados conferidos por SHA-256. Sem nova renderização integral ou homologação em dispositivos físicos. Amostras permanecem amostras.

## Pendências fora do lote

Nove arquivos com restrição de edição permanecem intactos. Exigem fontes editáveis autorizadas:

- O chamado da Fraternidade da Rosa-Cruz
- A Fraternidade de Shamballa
- A Gnosis original egípcia, tomos 1, 2 e 4
- Não há espaço vazio
- O mistério da vida e da morte
- O mistério das bem-aventuranças
- O mistério iniciático cristão: Dei gloria intacta

A atualização do título antigo “Arquignosis” nos tomos 2 e 4 não está incluída, pois esses arquivos estão entre os protegidos.

## Publicação e recuperação

O PR não publica produção. Staging usa o repositório separado, base `/pentagrama-staging`, noindex e sem CNAME. A revisão consiste em abrir os downloads e conferir os títulos. O merge depende de aceite e autorização próprios. Recuperação: reverter o commit por PR e republicar o artefato correspondente, mantendo as URLs.
