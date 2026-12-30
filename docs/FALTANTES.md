# Pentagrama: pendências do acervo de livros

## Estado vigente das conversões, 30/12/2026

[Conferência geral dos prioritários](ACERVO-PRIORITARIOS-FECHAMENTO.md): 35 de 37 com PDF textual e EPUB em staging; L007 e L069 dependem de fonte utilizável. DOCX/fontes arquivados. Revisão editorial pendente, inclusive as ressalvas próprias de cada exemplar. Restante do acervo fora desta etapa; sem produção.

**As contagens abaixo são o inventário histórico datado dos downloads, não a disponibilidade atual no staging.** O CSV preserva aquelas colunas e registra o estado atual em campos separados.

**Atualização editorial: 29/12/2026. Auditoria dos downloads: 22/12/2026.** Base do catálogo: commit `0b1d2b4596a19746cba9eee346e81a74a871362a`. Escopo:** 70 fichas da seção Livros = 69 livros/tomos + Agenda 2016**. Agenda excluída das contagens editoriais. Não é inventário completo dos lançamentos da editora.

Esta revisão substitui a lista anterior para **livros**. Revistas/avisos abaixo conservam a data original. Esta atualização documental não altera PDFs, EPUBs, vínculos ou páginas. O lote separado de 29 correções de metadados está descrito em [PDF-METADADOS](PDF-METADADOS.md).

O [CSV principal](ACERVO-EPUB.csv) também reúne três registros externos ao catálogo, identificados separadamente, e campos internos de formatos e revisão. [Definições e manutenção](ACERVO-CAMPOS.md). As contagens públicas abaixo mantêm o universo e a data da auditoria.

## Resumo e dimensões independentes

- **Disponibilidade:** 5 livros sem download; 62 com PDF; 2 com EPUB.
- **Integralidade dos 62 PDFs publicados:** 40 integrais por conferência estrutural (um deles com duplicação); 1 miolo integral sem capa; 21 amostras/parciais.
- **Representação dos 62 PDFs:** 6 em imagem sem texto; 9 em imagem com camada textual/OCR; 44 com texto extraível sem predomínio de imagem; 3 com cópia restrita, sem extração textual nesta rodada.
- **Recuperação interna:** 2 das 21 amostras têm candidato integral já localizado; 19 ainda não têm edição integral homologada nas fontes examinadas; entre eles, Reveille tem uma prova recebida posteriormente, conforme o estado interno abaixo. Uma terceira alternativa interna é edição diferente de um livro já integral no site.

As categorias se cruzam: os 6 PDFs sem texto são também amostras; dos 9 com OCR, 8 são integrais estruturais (um com duplicação) e 1 é amostra. Não somar essas listas como faltantes distintos. Integralidade não garante OCR correto nem EPUB pronto.

[Inventário completo e método](ACERVO-EPUB.md) · [CSV de 72 obras: 69 do catálogo e três externas](ACERVO-EPUB.csv).

## 1. Sem arquivo de livro vinculado: 5

As páginas existem, mas não oferecem PDF/EPUB. “Faltante” significa não localizado nas fontes examinadas, não inexistência universal.

- **L013** [Um novo chamado](https://pentagrama.org.br/livros/um-novo-chamado/).
- **L053** [A Gnosis original egípcia, tomo 3](https://pentagrama.org.br/produto/gnosis-original-egipcia-tomo-3/).
- **L068** [Chamados pelo coração do mundo](https://pentagrama.org.br/produto/chamados-pelo-coracao-do-mundo/).
- **L067** [O triunfo da Gnosis universal](https://pentagrama.org.br/produto/o-triunfo-da-gnosis-universal/).
- **L042** [O único necessário](https://pentagrama.org.br/produto/o-unico-necessario-2/).

**Próxima ação:** obter o original integral, identificar edição/idioma, conferir sumário e encerramento e confirmar direitos pertinentes. Não substituir por sinopse nem inventar download.

## 2. PDFs em imagem sem camada textual: 6

Extração no documento inteiro: zero texto; imagens de página confirmadas. **Todos são amostras**, portanto OCR isolado não recupera o livro inteiro.

- **L005** [Gnosis, religião interior](https://pentagrama.org.br/livros/gnosis-religiao-interior/) · 8 folhas PDF · Amostra/parcial confirmado.
- **L006** [Rosa-Cruzes ontem e hoje](https://pentagrama.org.br/livros/rosa-cruzes-ontem-e-hoje/) · 12 folhas PDF · Amostra/parcial confirmado.
- **L070** [Das forças mágicas da natureza](https://pentagrama.org.br/produto/das-forcas-magicas-da-natureza/) · 10 folhas PDF · Amostra/parcial confirmado.
- **L064** [Jacob Boehme - Pensamentos](https://pentagrama.org.br/produto/jacob-boehme-pensamentos-2/) · 10 folhas PDF · Amostra/parcial confirmado.
- **L060** [O Graal e a Rosacruz](https://pentagrama.org.br/produto/o-graal-e-rosacruz/) · 15 folhas PDF · Amostra/parcial confirmado.
- **L058** [O livro secreto de João: O evangelho apócrifo de João](https://pentagrama.org.br/produto/o-livro-secreto-de-joao-o-evangelho-apocrifo-de-joao/) · 9 folhas PDF · Amostra/parcial confirmado.

**Próxima ação:** procurar o original integral de cada obra; se a fonte aprovada só existir em imagem, transcrever/OCR e cotejar página a página, preservando o original. O piloto de um capítulo não elimina a pendência do restante da obra.

## 3. PDFs de imagem com camada textual/OCR: 9

A presença de texto selecionável não transforma páginas rasterizadas em original editorial estruturado. Contagens de imagem incluem capa e preliminares; qualidade do OCR não foi certificada por contagem.

| Livro | Folhas PDF | Folhas dominadas por imagem | Integralidade |
|---|---: |---: |---|
| L012 [Filosofia elementar da Rosacruz moderna](https://pentagrama.org.br/livros/filosofia-elementar-da-rosacruz-moderna/) | 235 | 235 | Integral: verificação estrutural |
| L014 [Christianopolis](https://pentagrama.org.br/livros/christianopolis/) | 121 | 121 | Integral: verificação estrutural |
| L028 [A Fraternidade de Shamballa](https://pentagrama.org.br/produto/fraternidade-de-shamballa-ebook/) | 98 | 96 | Integral: verificação estrutural |
| L023 [A Gnosis original egípcia, tomo 2](https://pentagrama.org.br/produto/gnosis-original-egipcia-tomo-2-ebook/) | 354 | 354 | Integral: verificação estrutural |
| L024 [A Gnosis original egípcia, tomo 4](https://pentagrama.org.br/produto/gnosis-original-egipcia-tomo-4-ebook/) | 236 | 236 | Integral com duplicação |
| L029 [A Gnosis universal](https://pentagrama.org.br/produto/a-gnosis-universal-ebook/) | 225 | 225 | Integral: verificação estrutural |
| L039 [Não há espaço vazio](https://pentagrama.org.br/produto/nao-ha-espaco-vazio-ebook/) | 82 | 81 | Integral: verificação estrutural |
| L032 [O mistério das bem-aventuranças](https://pentagrama.org.br/produto/o-misterio-das-bem-aventurancas-ebook/) | 104 | 103 | Integral: verificação estrutural |
| L059 [Paracelso - Sua filosofia e sua medicina atemporais](https://pentagrama.org.br/produto/paracelso-sua-filosofia-e-sua-medicina-atemporais/) | 12 | 11 | Amostra/parcial confirmado |

**Próxima ação:** usar fonte editorial quando disponível; do contrário, revisar a camada textual contra a imagem, incluindo títulos, notas, itálicos, citações, tabelas e caracteres. Não converter cegamente o OCR existente.

Atenção especial:
- **A Gnosis original egípcia, tomo 4:** páginas impressas 150–151 duplicadas nas folhas 138–141; capítulo XXVIII abre na 205, não 203 como indicado no sumário. Preservar o exemplar original e documentar qualquer correção na cópia editorial.
- **A Gnosis universal:** título da carta XI existe na imagem da folha 113, mas foi omitido pela extração automática.
- **Filosofia elementar da Rosacruz moderna:** estrutura integral conferida; OCR falho não deve servir de transcrição sem cotejo.
- **Paracelso:** o PDF público continua sendo amostra; recuperar a obra integral primeiro.

## 4. Arquivos amostrais ou parciais: 21

A relação abaixo considera o **arquivo que o público recebe**, não uma cópia interna mais completa.

- **L005** [Gnosis, religião interior](https://pentagrama.org.br/livros/gnosis-religiao-interior/) · 8 folhas PDF.
- **L006** [Rosa-Cruzes ontem e hoje](https://pentagrama.org.br/livros/rosa-cruzes-ontem-e-hoje/) · 12 folhas PDF.
- **L009** [Do castigo da alma](https://pentagrama.org.br/livros/do-castigo-da-alma/) · 15 folhas PDF.
- **L015** [Reveille! (Desperta!)](https://pentagrama.org.br/livros/reveille-desperta/) · 20 folhas PDF.
- **L017** [No caminho do Santo Graal](https://pentagrama.org.br/livros/no-caminho-do-santo-graal/) · 9 folhas PDF.
- **L049** [A Confessio da Fraternidade da Rosacruz](https://pentagrama.org.br/produto/confessio-da-fraternidade-da-rosacruz-2/) · 15 folhas PDF.
- **L061** [A rosa e a cabala](https://pentagrama.org.br/produto/rosa-e-cabala/) · 18 folhas PDF.
- **L065** [Algumas palavras do mais profundo do ser](https://pentagrama.org.br/produto/algumas-palavras-do-mais-profundo-do-ser/) · 10 folhas PDF.
- **L054** [As núpcias alquímicas de Christian Rosenkreuz I](https://pentagrama.org.br/produto/as-nupcias-alquimicas-de-christian-rosenkreuz-i/) · 14 folhas PDF.
- **L055** [As núpcias alquímicas de Christian Rosenkreuz II](https://pentagrama.org.br/produto/as-nupcias-alquimicas-de-christian-rosenkreuz-ii/) · 16 folhas PDF.
- **L070** [Das forças mágicas da natureza](https://pentagrama.org.br/produto/das-forcas-magicas-da-natureza/) · 10 folhas PDF.
- **L064** [Jacob Boehme - Pensamentos](https://pentagrama.org.br/produto/jacob-boehme-pensamentos-2/) · 10 folhas PDF.
- **L063** [O caminho universal](https://pentagrama.org.br/produto/o-caminho-universal/) · 11 folhas PDF.
- **L057** [O Evangelho da Verdade e O Evangelho de Maria - O conhecimento que ilumina](https://pentagrama.org.br/produto/o-evangelho-da-verdade-e-o-evangelho-de-maria-o-conhecimento-que-ilumina/) · 9 folhas PDF.
- **L043** [O evangelho dos doze santos](https://pentagrama.org.br/produto/o-evangelho-dos-doze-santos-2/) · 36 folhas PDF.
- **L060** [O Graal e a Rosacruz](https://pentagrama.org.br/produto/o-graal-e-rosacruz/) · 15 folhas PDF.
- **L066** [O livro de Mirdad](https://pentagrama.org.br/produto/o-livro-de-mirdad/) · 11 folhas PDF.
- **L058** [O livro secreto de João: O evangelho apócrifo de João](https://pentagrama.org.br/produto/o-livro-secreto-de-joao-o-evangelho-apocrifo-de-joao/) · 9 folhas PDF.
- **L056** [Os animais dos mistérios](https://pentagrama.org.br/produto/os-animais-dos-misterios/) · 9 folhas PDF.
- **L059** [Paracelso - Sua filosofia e sua medicina atemporais](https://pentagrama.org.br/produto/paracelso-sua-filosofia-e-sua-medicina-atemporais/) · 12 folhas PDF.
- **L062** [Sete vozes falam](https://pentagrama.org.br/produto/sete-vozes-falam/) · 12 folhas PDF.

### Integrais já localizados, mas não vinculados ao download público

| Obra | PDF público | Candidato interno | Situação |
|---|---|---|---|
| A Confessio da Fraternidade da Rosacruz |15 folhas, amostra |100 folhas, edição digital 2017 |Integral estrutural localizado; exige cotejo/aceite antes de substituir/publicar |
| O evangelho dos doze santos |36 folhas, amostra 2012 |203 folhas, edição digital 2016 |Integral estrutural localizado; exige cotejo/aceite antes de substituir/publicar |

Os candidatos internos foram reconferidos por hash. Localização não significa autorização de publicação; arquivos e caminhos privados não são incluídos no repositório. As outras 19 amostras continuam sem edição integral homologada. Reveille passou a ter uma prova interna de 94 folhas, sem homologação integral contra a edição histórica; isso não altera o download público.

## 5. Pendências de edição, capa e reutilização

- **Entre o silêncio e a luz:** 272 folhas de miolo integral; capa do exemplar PDF não recuperada. Não é livro ausente.
- **O mistério da vida e da morte:** PDF público integral de 2006, 96 folhas; alternativa interna digital 2017, 56 folhas, também integral estrutural. Menos folhas não significa resumo. A equipe deve escolher a edição após cotejo; não há substituição automática.
- As reclassificações de **Christianopolis**, **A Gnosis universal**, **Filosofia elementar** e tomos **II/IV** resultam da conferência estrutural de 22/12, não de novos downloads nem de aprovação editorial para conversão sem revisão.

## 6. Fontes com restrição de cópia: 3

- **L007** [O chamado da Fraternidade da Rosa-Cruz](https://pentagrama.org.br/livros/o-chamado-da-fraternidade-da-rosa-cruz/) · 462 folhas PDF · Integral: verificação estrutural.
- **L069** [A Gnosis original egípcia, tomo 1](https://pentagrama.org.br/produto/gnosis-original-egipcia-tomo-1/) · 262 folhas PDF · Integral: verificação estrutural.
- **L061** [A rosa e a cabala](https://pentagrama.org.br/produto/rosa-e-cabala/) · 18 folhas PDF · Amostra/parcial confirmado.

A inspeção de permissões é independente de integralidade e representação. Não foi feita extração textual desses 3 arquivos nem remoção de proteção. Solicitar à editora fonte autorizada e utilizável para a produção de EPUB.

## 7. EPUB já disponível: 2

- **L002** [Iniciação e libertação](https://pentagrama.org.br/livros/iniciacao-e-libertacao/).
- **L003** [Inspirações para um novo tempo](https://pentagrama.org.br/livros/inspiracoes-para-um-novo-tempo/).

Não são livros faltantes. Validar conteúdo, edição, sumário, metadados, navegação, imagens, acessibilidade e leitores; evitar reconversão desnecessária por PDF. A conferência atual de disponibilidade/hash não certifica conformidade EPUBCheck.

## 8. Fila recomendada para o projeto EPUB

1. **Recuperação editorial:** 5 sem arquivo e 19 amostras sem integral confirmado; resolver edição/capa e fontes com restrição. Essa frente não impede trabalhar nos títulos cuja fonte já esteja adequada.
2. **Conciliação dos candidatos internos:** Confessio e Evangelho dos doze santos; decidir a edição de Mistério da vida e da morte. Nenhum vínculo muda sem aprovação.
3. **Primeiro lote de conversão:** originais integrais com texto confiável; escolher um piloto curto e cotejar integralmente. Ter texto extraível não dispensa revisão de caracteres/ordem de leitura.
4. **Lote de imagem/OCR:** 8 integrais estruturais rasterizados, com revisão de OCR e tratamento documentado de duplicações. Os 6 sem texto e Paracelso entram após obter os exemplares integrais.
5. **Validação editorial e técnica:** comparar texto antes/depois, preservar autoria/sentido, verificar capítulos/notas/imagens e validar EPUB em leitor real e ferramenta de conformidade quando disponível. Alterações de conteúdo precisam de registro e aceite humano.

## 9. Texto selecionável, arquivo parcial e cópia quebrada

**Texto extraível não prova integralidade nem boa transcrição.** Há 13 amostras entre os 44 PDFs sem predomínio de imagem, mais 1 amostra entre os 9 com OCR: 14 parciais entre os 53 PDFs com texto extraído nesta rodada.

A extração integral encontrou hifens de fim de linha em 50 desses PDFs, caracteres de controle em 2, uso privado em 14 e ligaturas em 13. As categorias se cruzam; hifenização e ligaturas não são erros por si. A conferência visual confirmou exemplos de letras perdidas, símbolos não portáveis e rodapé entrando no texto corrido.

[Análise, exemplos e limites](QUALIDADE-TEXTO.md). O [CSV](ACERVO-EPUB.csv) agora inclui indicadores por livro e próximas ações. Sem teste de copiar/colar em todos os aplicativos e sem certificação editorial palavra a palavra; nenhum PDF foi modificado.

## Estado interno atualizado em 29/12/2026

As sete provas verificadas de Shamballa, Não há espaço vazio, O mistério da vida e da morte, O mistério das bem-aventuranças, Dei gloria intacta, Gnosis II e Gnosis IV integram o candidato do PR13 para revisão em staging. [Escopo e verificações](PDF-RECONSTRUCOES.md). A auditoria de produção abaixo continua datada; ainda não houve merge.

Este controle continua sendo a referência de faltantes e parciais. Os campos públicos acima e no CSV conservam a data da auditoria: receber, recompor ou entregar uma prova internamente não significa substituir o arquivo público. Os novos campos `data_estado_interno`, `estado_interno` e `proxima_acao_interna` do mesmo CSV distinguem essas dimensões.

- **L028, A Fraternidade de Shamballa:** prova integral recomposta de 98 folhas, com DOCX cotejado e fonte editável, entregue para revisão. Referências e páginas recompostas inspecionadas; pacote regenerado e comparado. Falta aceite editorial humano. Não publicada em produção. Autoria visualmente conferida: J. van Rijckenborgh e Catharose de Petri. EPUB integral e PDF v2 preparados e verificados; acento corrigido na folha 8, com histórico preservado. [Formatos e limites](SHAMBALLA-FORMATOS.md).
- **L039, Não há espaço vazio:** prova integral recomposta de 82 folhas, com DOCX cotejado e fonte editável, entregue para revisão. Referências e páginas recompostas inspecionadas; pacote regenerado e comparado. Falta aceite editorial humano. Não publicada em produção. EPUB integral verificado e arquivado, sem mudar o PDF/DOCX. [Formatos e limites](NAO-HA-ESPACO-VAZIO-FORMATOS.md).
- **L036, O mistério da vida e da morte:** prova integral recomposta de 96 folhas da terceira edição revista de 2006; PDF, DOCX cotejado e fonte editável entregues. Cotejo por folha e regeneração do pacote verificados. Revisão editorial humana pendente; sem publicação em produção. PDF v2 e EPUB integral verificados; corrigida a ordem textual da folha 76, com DOCX sincronizado e histórico preservado. [Formatos e limites](MISTERIO-VIDA-MORTE-FORMATOS.md).
- **L032, O mistério das bem-aventuranças:** prova integral recomposta de104 folhas da terceira edição revista e corrigida de2007; PDF, DOCX cotejado e fonte editável entregues. Cotejo por folha e regeneração do pacote verificados. Revisão editorial humana pendente; sem publicação em produção. PDF v2 e EPUB integral verificados; acento da folha 58 corrigido conforme imagem, DOCX sincronizado e histórico preservado. [Formatos e limites](MISTERIO-BEM-AVENTURANCAS-FORMATOS.md).
- **L037, Dei gloria intacta:** prova integral recomposta de239 folhas da terceira edição brasileira revisada e corrigida de 2003; PDF, DOCX e fonte editável entregues. Extração digital sem OCR; fontes/provas inspecionadas, texto e regeneração verificados. Revisão humana pendente; sem publicação em produção. EPUB integral verificado e editáveis arquivados, reutilizando PDF/DOCX cotejados. Uma grafia de hífen permanece para revisão humana. [Formatos e limites](DEI-GLORIA-FORMATOS.md).
- **L023, Gnosis original egípcia II:** prova integral recomposta354folhas, edição1986; PDF, DOCX e fonte editável entregues, regeneração354/354verificada. Saltos de numeração e divergências do índice histórico registrados. Revisão humana pendente; sem produção. EPUB integral verificado e editáveis arquivados; PDF/DOCX cotejados preservados. Ressalvas históricas e revisão humana pendentes. [Formatos e limites](GNOSIS-II-FORMATOS.md).
- **L024, Gnosis original egípcia IV:** prova integral recomposta de236folhas, edição1991; PDF, DOCX e fonte editável entregues, regeneração236/236verificada. Duplicação150–151 preservada,19números pares ausentes registrados e sete destinos divergentes do sumário documentados. Leitura danificada na folha74 depende de revisão editorial. Sem produção. EPUB integral verificado e editáveis arquivados; PDF/DOCX cotejados preservados. Ressalvas históricas e revisão humana pendentes. [Formatos e limites](GNOSIS-IV-FORMATOS.md).
- **L015, Reveille:** prova Rev3 recebida, PDF de 94 folhas, DOCX e EPUB preservados; proposta posterior de correções em DOCX, sem PDF correspondente. Comparação integral com a edição histórica ainda pendente. Não confundir a amostra pública, a prova Rev3 e a proposta de texto corrigido.
- **Ausências, parciais e bloqueios:** nenhum novo exemplar dos cinco livros sem download foi recuperado nesta etapa. Os três bloqueios de cópia continuam pendentes. Reconstruir sete livros já integrais não resolve as amostras restantes.

**Manutenção:** a cada entrada ou entrega, reconciliar por ID de obra, edição e hash; atualizar este documento e os campos internos do CSV, mantendo a evidência e a data dos downloads públicos. O acervo interno guarda os caminhos e versões; caminhos privados, transcrições e documentos internos não entram no repositório. Só encerrar uma pendência de publicação após autorização e verificação do arquivo efetivamente servido. Revistas não foram reauditadas nesta atualização.

## 10. Pendências históricas de revistas e avisos

**Fora da atualização de livros de 22/12.** Mantidas para não perder as pendências anteriores, sem afirmar nova conferência.

### Revistas sem PDF (conferência 04/11): 9

- 2007 Número 4
- 2010 Número 1
- 2010 Número 2
- 2010 Número 3
- 2010 Número 5
- 2010 Número 6
- 2013 Número 2
- 2013 Número 6
- 2014 Número 3

### Revistas sem texto extraível (conferência 07/11): 9

- [Revista Ano 19 Número 1](https://pentagrama.org.br/produto/revista-ano-19-numero-1/) · [PDF](https://pentagrama.org.br/assets/media/fd8cb85481c8-pentagrama-no-01-ano-19-1997.pdf)
- [Revista Ano 19 Número 5](https://pentagrama.org.br/produto/revista-ano-19-numero-5/) · [PDF](https://pentagrama.org.br/assets/media/f875a06f9a9e-pentagrama-no-05-ano-19-1997.pdf)
- [Revista Ano 19 Número 6](https://pentagrama.org.br/produto/revista-ano-19-numero-6/) · [PDF](https://pentagrama.org.br/assets/media/a1a772b9c76c-pentagrama-no-06-ano-19-1997.pdf)
- [Revista Ano 20 Número 6](https://pentagrama.org.br/produto/revista-ano-20-numero-6/) · [PDF](https://pentagrama.org.br/assets/media/adb91ddec1a5-pentagrama-no-06-ano-20-1998.pdf)
- [Revista Ano 21 Número 2](https://pentagrama.org.br/produto/revista-ano-21-numero-2/) · [PDF](https://pentagrama.org.br/assets/media/74d2e1c98196-pentagrama-no-02-ano-21-1999.pdf)
- [Revista Ano 22 Número 3](https://pentagrama.org.br/produto/revista-ano-22-numero-3/) · [PDF](https://pentagrama.org.br/assets/media/a7d956bd858d-pentagrama-no-03-ano-22-2000.pdf)
- [Revista Ano 22 Número 4](https://pentagrama.org.br/produto/revista-ano-22-numero-4/) · [PDF](https://pentagrama.org.br/assets/media/6bd80f54067c-pentagrama-no-04-ano-22-2000.pdf)
- [Revista Ano 23 Número 5](https://pentagrama.org.br/produto/revista-ano-23-numero-5/) · [PDF](https://pentagrama.org.br/assets/media/469a6c3ef90c-pentagrama-no-05-an0-23-2001.pdf)
- [Revista Ano 23 Número 6](https://pentagrama.org.br/produto/revista-ano-23-numero-6/) · [PDF](https://pentagrama.org.br/assets/media/b60818c2d6e2-pentagrama-no-06-ano-23-2001.pdf)

### Arquivos de aviso, não livros (conferência 04/11)

- `luz-sobre-montanha-cristal.pdf`
- `pequenos-orfaos.pdf`
- `trabalho-servico-humanidade.pdf`

O conteúdo identificado era somente “Temporariamente indisponível”. Preservar nomes literais; não inferir identidade editorial apenas pelo nome de arquivo.

## Limites

Conferência técnica e reconciliação de exemplares; não leitura editorial palavra a palavra de todos os livros. Catálogo, downloads, integralidade, edição, representação gráfica e direito de publicação são campos distintos. Não afirma cobertura de lançamentos ainda fora do site. As novas reconstruções internas estão discriminadas acima; conversão EPUB e publicação são etapas separadas, não executadas por esta atualização documental. Sem URLs novas, alteradas ou removidas no site.

### L001: formatos integrais de 2025

PDF textual com mapeamento corrigido e EPUB integral verificados; DOCX bruto/estruturado e fontes arquivados. Inspeção visual amostral, sem revisão geral de português; original editorial editável não confirmado. [Escopo e limites](ROSACRUZ-AUREA-FORMATOS.md). Sem produção.

### L004: formatos integrais de 2021

PDF textual preservado e EPUB integral verificado; DOCX bruto/estruturado e editáveis arquivados. [Escopo, verificação e pendências editoriais](CAOS-EXTERIOR-FORMATOS.md). Sem revisão geral de português nem produção.

### L008: formatos integrais de 2011

PDF original textual preservado e EPUB integral verificado; extração conciliada em DOCX estruturado, além do bruto histórico. [Escopo, verificação e pendências](GRANDE-REVOLUCAO-FORMATOS.md). Sem revisão geral de português nem produção.

### L010: formatos integrais de 2006

PDF textual com mapeamento corrigido e EPUB integral verificado; DOCX bruto/estruturado arquivados, originais preservados. [Escopo, verificação e pendências](VERBO-VIVENTE-FORMATOS.md). Sem capa externa no exemplar, revisão linguística geral ou produção.

### L011: formatos integrais de 2003

PDF textual com autoria corrigida e EPUB integral; DOCX bruto/estruturado e fontes arquivados. [Escopo e pendências](TRANSFIGURACAO-FORMATOS.md). Sem capa externa no exemplar, revisão geral de português ou produção.

### L012: recomposição integral de 2003

PDF com miolo em texto e EPUB integral; DOCX bruto/cotejado e fontes arquivados. [Escopo, paginação e pendências editoriais](FILOSOFIA-ELEMENTAR-FORMATOS.md). A condição de digitalização do inventário anterior refere-se ao original, preservado no histórico. A nova prova não equivale a revisão de português ou homologação. Sem produção.

### L014: recomposição integral de 1985

PDF com miolo em texto e EPUB integral; DOCX bruto/cotejado e fontes arquivados. [Escopo, paginação e pendências editoriais](CHRISTIANOPOLIS-FORMATOS.md). A classificação de digitalização do inventário anterior refere-se ao original, preservado no histórico. A nova prova não equivale a revisão de português ou homologação. Sem produção.

### L016: formatos integrais de 2014

PDF textual com mapeamento corrigido e EPUB integral verificado; DOCX bruto/estruturado arquivados, originais preservados. [Escopo, verificação e pendências](NOVO-SINAL-FORMATOS.md). Sem capa externa no exemplar; erros já impressos exigem revisão editorial. Sem revisão linguística geral ou produção.

### L018: formatos integrais de 2013

PDF textual com mapeamento corrigido e EPUB integral verificado; DOCX bruto/estruturado arquivados, originais preservados. [Escopo, verificação e pendências](NOVO-CADUCEU-FORMATOS.md). Sem capa externa no exemplar; erros já impressos exigem revisão editorial. Sem revisão linguística geral ou produção.

### L019: formatos integrais de 2010

Novo PDF textual recomposto e EPUB integral verificado; DOCX bruto/estruturado arquivados, original e restrições preservados. [Escopo, verificação e pendências](SINAIS-PODEROSOS-FORMATOS.md). Fontes livres substitutas; divergência de ISBN e erros impressos exigem revisão editorial. Sem revisão linguística geral ou produção.

### L020: formatos integrais de 2012

Novo PDF textual recomposto e EPUB integral verificado; DOCX bruto/estruturado arquivados, original e restrições preservados. [Escopo e pendências](SENDA-LIBERTADORA-FORMATOS.md). Fontes livres substitutas; grafias impressas preservadas, revisão humana pendente. Sem produção.

### L021: formatos integrais de 2017

PDF textual com 52 restaurações dirigidas e EPUB integral verificado; DOCX bruto/estruturado arquivados. Originais preservados. [Escopo e pendências](VESTE-DE-LUZ-FORMATOS.md). Revisão editorial das restaurações e das falhas impressas restantes pendente. Sem produção.

### L022: formatos integrais de 2010

Novo PDF textual de 58 folhas e EPUB verificado; DOCX bruto/estruturado arquivados. [Escopo e pendências](FRATERNIDADE-MUNDIAL-FORMATOS.md). Original e restrições preservados. Datas conflitantes e grafias impressas sinalizadas para revisão humana. Sem produção.

### L027: formatos integrais de 2011

PDF de 104 folhas com mapeamento corrigido e EPUB verificado; DOCX bruto/estruturado arquivados. [Escopo e limites](SELO-RENOVACAO-FORMATOS.md). Sem capa externa na fonte; divergências bibliográficas e tipográficas preservadas. Revisão editorial pendente; sem produção.

### L029: recomposição integral de 1985

PDF com miolo em texto e EPUB integral; DOCX bruto/cotejado e fontes arquivados. [Escopo, paginação e pendências editoriais](GNOSIS-UNIVERSAL-FORMATOS.md). A classificação de digitalização do inventário anterior refere-se ao original preservado. A nova prova não equivale a revisão de português ou homologação. Sem produção.

### L030: formatos integrais de 2010

PDF original textual preservado e EPUB integral verificado; extração conciliada em DOCX estruturado, além do bruto histórico. [Escopo, verificação e pendências](GNOSIS-CHINESA-FORMATOS.md). Sem revisão geral de português ou produção.

### L031: formatos integrais de 2014

PDF textual com aparência preservada e EPUB integral verificados. DOCX bruto/estruturado e editáveis arquivados. [Escopo e pendências](TRIPLICE-ALIANCA-FORMATOS.md). Fonte sem capa externa; revisão humana pendente. Semprodução.

### L033: formatos integrais

Quarta edição brasileira, de 2011, comentada por J. van Rijckenborgh. PDF textual original de 162 folhas preservado; EPUB refluível com notas, sumário e glossário navegáveis. DOCX bruto/estruturado e editáveis arquivados; [escopo e pendências](NUCTEMERON-FORMATOS.md). Revisão humana pendente; sem produção.

### L034: formatos integrais

Segunda edição brasileira, de 2012, de J. van Rijckenborgh. PDF textual original de 90 folhas preservado; EPUB refluível com notas, sumário e glossário navegáveis. DOCX bruto/estruturado e editáveis arquivados; [escopo e pendências](LUZ-DO-MUNDO-FORMATOS.md). Revisão humana pendente; sem produção.

### L035: formatos integrais

Segunda edição brasileira, de 2007, de J. van Rijckenborgh, corrigida e revisada pela edição holandesa de 1989. PDF textual original de 290 folhas preservado; EPUB refluível com notas, sumário e glossário navegáveis. DOCX bruto/estruturado e editáveis arquivados; [escopo e pendências](GNOSE-ATUAL-FORMATOS.md). Revisão humana pendente; sem produção.

### L038: formatos integrais

Primeira edição digital, de 2018, de J. van Rijckenborgh, com prefácio de Catharose de Petri. PDF textual de 320 folhas com restaurações dirigidas; EPUB refluível com notas, sumário e glossário navegáveis. O exemplar anterior permanece arquivado. DOCX bruto/estruturado e editáveis arquivados; [escopo e pendências](PISTIS-SOPHIA-FORMATOS.md). Revisão humana pendente; sem produção.

### L040: formatos integrais

Segunda edição brasileira revisada e corrigida, de 2003, de J. van Rijckenborgh. PDF textual original de 74 folhas preservado; EPUB refluível com oito capítulos, índice e quatro notas navegáveis. DOCX bruto/estruturado e editáveis arquivados; [escopo e pendências](REMEDIO-UNIVERSAL-FORMATOS.md). Revisão humana pendente; sem produção.

### L046: formatos integrais

Primeira edição eBook, de 2016, do Lectorium Rosicrucianum, Série Renovação 1. PDF textual original de 63 folhas preservado; EPUB integral com navegação e legendas ampliáveis das figuras. DOCX bruto/estruturado e editáveis arquivados; [escopo e pendências](SETE-RAIOS-FORMATOS.md). Revisão humana pendente; sem produção.

### L047: formatos integrais

Terceira edição, de 2016, de J. van Rijckenborgh. PDF textual de 385 folhas com cinco travessões e autor dos metadados corrigidos, sem mudança visual; EPUB integral com notas, sumário e glossário navegáveis. Original preservado. DOCX bruto/estruturado e editáveis arquivados; [escopo e pendências](NOVO-HOMEM-FORMATOS.md). Revisão humana pendente; sem produção.

### L049: formatos integrais

Primeira edição digital, de 2017, de J. van Rijckenborgh. PDF textual integral de 100 folhas substitui a amostra anterior de 15 folhas; título/autoria preenchidos nos metadados, sem alterar conteúdo ou aparência. EPUB integral com manifesto, oito capítulos e quatro notas navegáveis. Amostra e original integral preservados. DOCX bruto/estruturado e editáveis arquivados; [escopo e pendências](CONFESSIO-FORMATOS.md). Revisão humana pendente; sem produção.

### L050: formatos integrais

Primeira edição digital, de 2020, do Lectorium Rosicrucianum, Série Renovação 3. PDF textual original de 83 folhas preservado; EPUB integral com dez capítulos, textos intercalados, apêndice e quinze notas navegáveis. DOCX bruto/estruturado e editáveis arquivados; [escopo e pendências](BUSCA-CONSCIENCIA-FORMATOS.md). Revisão humana pendente; sem produção.

### L051: formatos integrais

Primeira edição Versão eBook, de 2018, do Lectorium Rosicrucianum, Série Renovação 2. PDF textual original de 65 folhas preservado; EPUB integral com sete capítulos, textos intercalados, apêndice e três notas navegáveis. DOCX bruto/estruturado e editáveis arquivados; [escopo e pendências](SAUDE-CURA-FORMATOS.md). Revisão humana pendente; sem produção.

### L052: formatos do miolo sem capa

Série Renovação 6, Pentagrama Publicações. Rosto e expediente de 2025; ficha catalográfica de 2024. Autor individual não identificado nos créditos. PDF textual selecionado de 272 folhas preservado; EPUB com prefácio, 35 capítulos, bibliografia e 19 notas. Capa externa não fornecida. A página 232 da fonte tem uma frase interrompida, preservada sem completar por conjectura. DOCX bruto/estruturado e editáveis arquivados; [escopo e pendências](ENTRE-SILENCIO-LUZ-FORMATOS.md). Revisão humana pendente; sem produção.
