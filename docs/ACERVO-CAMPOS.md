# Cadastro do acervo: campos e manutenção

O controle principal é [ACERVO-EPUB.csv](ACERVO-EPUB.csv): uma linha por obra/tomo, com ID estável. São 72 registros nesta revisão: 69 do catálogo público e três registros externos identificados por `catalogo_atual=Não`. A Agenda 2016 não é livro. Isso não significa que todos os lançamentos da editora estejam inventariados.

## Dimensões independentes

- `autor`, `fonte_autoria`, `serie`, `grupo_autoria`: autoria declarada no catálogo ou fonte bibliográfica identificada. Autoria coletiva exige evidência; não deve ser usada como preenchimento automático quando os créditos não identificam autor. Série não equivale a autoria. Obras comentadas podem estar creditadas ao comentador no catálogo. Coautorias contam uma única vez.
- Colunas preexistentes `pagina` até `observacao_extracao`: retrato do download auditado, não do melhor exemplar interno. `folhas_pdf` é a contagem do PDF público nessa auditoria; os campos antigos foram preservados. Registros externos não recebem URL ou download fictício.
- `exemplar_publicado_editora_preservado`: presença de uma cópia publicada ou de exemplar interno/backup. Não comprova posse de original editorial editável.
- `original_editorial_editavel_status`: status do arquivo de produção editorial, por exemplo InDesign ou Word de origem. Ausência de confirmação não equivale a perda. Um DOCX extraído ou reconstruído não passa a ser original da editora.
- `pdf_referencia_*`: hash, folhas, edição e escopo do exemplar interno selecionado para consulta. Edições alternativas permanecem no histórico; não são fundidas.
- `integralidade_interna`: integral estrutural, miolo sem capa, provável, amostra/parcial, prova recebida, EPUB existente ou ausência. Contagem de folhas não prova integralidade.
- `pdf_qualidade_tecnica`, `pdf_camada_textual`: alcance dos testes efetivos. Texto selecionável, qualidade da extração, aparência e homologação editorial são campos diferentes. Triagem não é selo de qualidade.
- `epub_local_status`, `epub_escopo`, `epub_sha256`, `epub_validacao`: existência, extensão e teste do EPUB. Piloto de capítulo não conta como livro completo; arquivo recebido não é automaticamente homologado.
- `extracao_nossa_status`, `docx_extracao_status`: texto bruto versus ficha sem texto. Bloqueio de cópia e ausência de camada textual não são extrações bem-sucedidas.
- `texto_cotejado_status`: cotejo integral, parcial/piloto ou não realizado. Cotejo do OCR com a imagem não é revisão geral de português.
- `revisao_linguistica_nossa`: registra o alcance do trabalho linguístico feito nesta organização, não nega revisão da edição histórica.
- `fonte_editavel_derivada`: fonte de reconstrução/diagramação ou proposta de texto; não confundir com o original editorial.
- `revisao_humana_status`, `parecer_qualidade_editorial`: aceite e parecer editorial explícitos, separados da validação técnica.
- `quantidade_versoes_pdf`, `paginas_variantes`: versões por obra, não número de livros. A referência escolhida é identificada por hash.
- `copia_referencia_permitida`: permissões do exemplar selecionado. Não remover proteções para converter.
- `publicacao_interna_status`: acervo local, candidato/PR, staging e produção separados. Atualizar somente conforme evidência do destino.
- `data_estado_interno`, `estado_interno`, `proxima_acao_interna`: notas já existentes da preparação editorial, preservadas.
- `pendencia_editorial_manual`, `evidencia_editorial_manual`: decisão e fundamento humanos, sem dados pessoais, conversas ou caminhos privados.
- `data_consolidacao`: atualização da visão interna; não substitui a data de auditoria do download público.

## Atualização a cada entrada ou entrega

1. Identificar obra, volume, edição, fonte e hash; preservar a versão anterior. Conciliar os manifestos de arquivos, sem duplicar a obra por formato ou revisão.
2. Atualizar esta mesma linha do CSV. Preencher somente o que foi observado; deixar desconhecidos explícitos. Manter o inventário público datado até uma nova conferência do arquivo servido.
3. Preservar os campos de decisão humana: `original_editorial_editavel_status`, `parecer_qualidade_editorial`, `revisao_humana_status`, `pendencia_editorial_manual` e `evidencia_editorial_manual`. Troca de exemplar exige reavaliar a aplicabilidade da decisão anterior; não transferir aprovação entre hashes.
4. Vincular testes e estado de publicação ao hash exato de cada formato; uma atualização do cadastro não deve apagar uma verificação registrada nem transferi-la para outra versão. Conferir contagens, integridade dos arquivos, formatos, links e limites de revisão. Atualizar as vistas internas de consulta a partir deste controle; caminhos privados ficam fora do repositório.
5. Executar `python3 tools/check_acervo.py` e revisar o diff. Não publicar informações privadas ou fórmulas embutidas em células.
6. Para uma nova entrega validada, atualizar o PR e o staging autorizados; conferir os bytes servidos e só então registrar o resultado. Produção continua dependendo de autorização específica.

Manter atualizado é parte do fluxo de cada recebimento, correção ou entrega; não há sincronização mágica entre arquivo local, CSV, site e planilha baixada. Uma cópia exportada é um snapshot. Não foram criados agendamentos por este procedimento.

## Limites desta consolidação

Dados conferidos por reabertura do CSV e conciliação dos manifestos; abertura visual em Excel/Calc não realizada. Não houve nova revisão editorial completa de todas as obras. As sete reconstruções anteriores mantêm seus registros de validação e revisão humana pendente. Reveille Rev3, proposta posterior de texto e amostra pública continuam distinguidos. [Pendências](FALTANTES.md) e [reconstruções](PDF-RECONSTRUCOES.md).
