# Shamballa: PDF textual e EPUB para revisão

Prova integral da edição de 2007, de J. van Rijckenborgh e Catharose de Petri. PDF com 98 folhas e EPUB refluível. A paginação do EPUB depende do leitor e do tamanho da fonte.

## Alterações e fidelidade

- EPUB gerado da fonte cotejada da reconstrução, sem repetir OCR: 2.516 blocos de origem cobertos, reorganizados em 508 blocos refluídos; 363 hifenizações de fim de linha examinadas. Hífens lexicais preservados.
- Capa, créditos, sumário, dez capítulos, biografia, glossário, catálogo histórico, contracapa e seis notas preservados. Notas com chamada e retorno; navegação e referências à paginação original.
- Corrigida uma perda de acento da primeira recomposição: `cir-/culo` passou a `cír-/culo` na folha 8 (página impressa 7), conforme a imagem original. PDF v2, DOCX cotejado e EPUB sincronizados. Não é modernização da grafia nem revisão geral de português.
- PDF v2: texto e pixels das outras 97 folhas inalterados; 13 marcadores e 13 links preservados. Versões anteriores e DOCX/fontes editáveis arquivados internamente.

## Verificação e limites

- EPUB: integridade ZIP/XML, manifesto, sequência de leitura e 161 destinos locais conferidos; 18 entradas de navegação e seis notas com retorno.
- Texto completo comparado à fonte e ao texto renderizado em MuPDF, em duas larguras e com fonte ampliada. Nenhum texto fora dos limites nesses três testes. Inspeção visual amostral de créditos, prefácio, citação, catálogo, notas e encerramento.
- EPUB regenerado do pacote editável com recursos idênticos. Folha 8 do PDF regenerada do pacote com texto e pixels idênticos; as outras 97 reaproveitam as provas anteriores, sem nova regeneração independente completa nesta revisão.
- Não executado EPUBCheck; não homologados todos os leitores ou dispositivos. DOCX reaberto e comparado, sem renderização em Word/Writer. Teste visual da página web em navegador indisponível nesta sessão.
- Prova técnica para revisão, não edição linguisticamente revisada ou aprovada. Cotejo e testes não garantem ausência absoluta de erros. Aceite editorial humano permanece pendente.

## Arquivos e URLs

- PDF SHA256: `f52cafcc00e7298e808be4e2ce85fdef1b0c45be7515d5a16c7a4330b1214628`.
- EPUB SHA256: `946ffb38fd4b191a6d30ed63aac8fce04ab79583e1c953ffc36de03f08d2eae2`.
- Mantido o PDF em `/assets/media/ac3c2b7d5d95-fraternidade-shamballa.pdf`; conteúdo atualizado, prefixo histórico não é o hash atual.
- Novo EPUB: `/assets/media/946ffb38fd4b-fraternidade-shamballa.epub`.
- Mesmas páginas: `/produto/fraternidade-de-shamballa-ebook/` e alias `/produto/fraternidade-de-shamballa/`, com aviso de prova e novo link. Nenhuma URL removida.
- Controle principal: [ACERVO-EPUB.csv](ACERVO-EPUB.csv). PR e staging para revisão; produção depende de autorização específica de merge. Recuperação por reversão do commit e republicação do artefato anterior.
