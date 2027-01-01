# Inventário de livros para planejamento EPUB

**Cadastro principal ampliado em 29/12/2026:** [CSV](ACERVO-EPUB.csv) com 72 registros, 69 do catálogo e 3 externos, autoria, folhas, procedência, formatos e níveis de revisão. [Dicionário de campos e manutenção](ACERVO-CAMPOS.md). As seções abaixo conservam o levantamento dos 69 downloads de 22/12; não representam a extensão atual do arquivo interno. Colunas históricas preservadas.

Data: 22/12/2026. [Pendências e prioridades](FALTANTES.md) · [CSV editável](ACERVO-EPUB.csv) · [Qualidade de extração e cópia](QUALIDADE-TEXTO.md).

## Universo e identidade

69 livros/tomos do catálogo público; Agenda 2016 separada. 62 PDFs, 2 EPUBs e 5 fichas sem download. Cada linha é uma obra/tomo identificado, mas a integralidade/representação se refere ao exemplar público cujo hash consta no CSV. Não representa todo o catálogo editorial futuro.

## Método e alcance

- Catálogo público e cinco páginas sem download reconferidos em 22/12; 65 arquivos (incluindo a agenda) responderam HTTP 200 na conferência de cabeçalhos, com tamanhos correspondentes. GET completo/hash realizado em 22/12 às 13:02 UTC, reaproveitado após comparar os bytes locais com os hashes daquela coleta e confirmar mesma revisão da fonte.
- Estrutura dos 63 PDFs locais (62 livros e 1 agenda), total 7334 folhas, inspecionada sequencialmente com PyMuPDF. Não houve novo OCR ou conversão. Para os 3 livros com cópia restrita, o texto não foi extraído; suas contagens textuais ficam vazias, não zero.
- “Imagem sem camada textual”: nenhum texto extraído em todas as folhas e presença de imagem de página. Todos os 6 casos são amostras.
- “Digitalização com camada textual/OCR”: imagem ocupa pelo menos 70% da área em pelo menos 50% das folhas interiores, excluídas duas primeiras e última. Os 9 casos também têm objetos textuais invisíveis, evidência de camada OCR. O critério geométrico é triagem técnica, não certificado de qualidade do texto; páginas ilustradas pontuais não tornam um livro inteiro digitalização.
- “Texto extraível sem predomínio de imagem”: há texto extraído e não predomina imagem de página pelo critério acima. Não comprova origem digital nativa, codificação perfeita, revisão textual ou ausência de imagens. Há 44 livros nessa classe; os 3 com cópia restrita são registrados separadamente.
- Integralidade recuperada da auditoria por exemplar de 04/11 e reconciliada pelo hash do download. Conferência estrutural de 22/12 atualizou 5 exemplares: 26 capítulos de Filosofia elementar; 10 comentários de Christianopolis; 41 seções do tomo II; 34 seções do tomo IV; 20 cartas de Gnosis universal. Não é cotejo integral com exemplar físico. O tomo IV preserva a ressalva de duplicação; o miolo de Entre o silêncio e a luz preserva falta de capa.
- Candidatos internos de 100, 203 e 56 folhas novamente verificados por hash. Não incluídos arquivos, caminhos de servidor ou links de backups no repositório.
- Representação gráfica conferida por objetos em todas as folhas e inspeção visual seletiva. Não confundir isso com nova leitura integral do conteúdo de cada obra. Fontes/hash e próximas ações estão no CSV; evidências operacionais detalhadas permanecem fora da árvore pública.

## Critérios de aceitação futuros

Antes de cada EPUB: identificar original/edição e direitos; conferir estrutura completa; manter transcrição de referência; registrar correções antes/depois; validar texto, ordem de leitura, títulos, notas, imagens, sumário, links e metadados nos arquivos finais; usar EPUBCheck e leitores pertinentes quando disponíveis; registrar limites não testados. Não retirar proteções de arquivos para realizar a conversão. Ausência de erro de ferramenta não equivale a aceite editorial.

## Relação completa

Os grupos abaixo são mutuamente exclusivos somente quanto à disponibilidade/integralidade. As listas de imagem/OCR em FALTANTES.md cruzam esses grupos.

### Sem download: 5

- **L053 [A Gnosis original egípcia, tomo 3](https://pentagrama.org.br/produto/gnosis-original-egipcia-tomo-3/)** · Sem arquivo público. Obter original integral e identificar edição/direitos.
- **L068 [Chamados pelo coração do mundo](https://pentagrama.org.br/produto/chamados-pelo-coracao-do-mundo/)** · Sem arquivo público. Obter original integral e identificar edição/direitos.
- **L067 [O triunfo da Gnosis universal](https://pentagrama.org.br/produto/o-triunfo-da-gnosis-universal/)** · Sem arquivo público. Obter original integral e identificar edição/direitos.
- **L042 [O único necessário](https://pentagrama.org.br/produto/o-unico-necessario-2/)** · Sem arquivo público. Obter original integral e identificar edição/direitos.
- **L013 [Um novo chamado](https://pentagrama.org.br/livros/um-novo-chamado/)** · Sem arquivo público. Obter original integral e identificar edição/direitos.

### Amostra/parcial confirmado: 21

- **L049 [A Confessio da Fraternidade da Rosacruz](https://pentagrama.org.br/produto/confessio-da-fraternidade-da-rosacruz-2/)** · Texto extraível sem predomínio de imagem · 15 folhas. Usar candidato integral interno após cotejo/aceite; não converter a amostra pública como livro.
- **L061 [A rosa e a cabala](https://pentagrama.org.br/produto/rosa-e-cabala/)** · Cópia restrita: fonte editorial necessária · 18 folhas. Obter original integral antes do EPUB completo; amostra não resolve a obra.
- **L065 [Algumas palavras do mais profundo do ser](https://pentagrama.org.br/produto/algumas-palavras-do-mais-profundo-do-ser/)** · Texto extraível sem predomínio de imagem · 10 folhas. Obter original integral antes do EPUB completo; amostra não resolve a obra.
- **L054 [As núpcias alquímicas de Christian Rosenkreuz I](https://pentagrama.org.br/produto/as-nupcias-alquimicas-de-christian-rosenkreuz-i/)** · Texto extraível sem predomínio de imagem · 14 folhas. Obter original integral antes do EPUB completo; amostra não resolve a obra.
- **L055 [As núpcias alquímicas de Christian Rosenkreuz II](https://pentagrama.org.br/produto/as-nupcias-alquimicas-de-christian-rosenkreuz-ii/)** · Texto extraível sem predomínio de imagem · 16 folhas. Obter original integral antes do EPUB completo; amostra não resolve a obra.
- **L070 [Das forças mágicas da natureza](https://pentagrama.org.br/produto/das-forcas-magicas-da-natureza/)** · Imagem sem camada textual · 10 folhas. Obter original integral antes do EPUB completo; amostra não resolve a obra.
- **L009 [Do castigo da alma](https://pentagrama.org.br/livros/do-castigo-da-alma/)** · Texto extraível sem predomínio de imagem · 15 folhas. Obter original integral antes do EPUB completo; amostra não resolve a obra.
- **L005 [Gnosis, religião interior](https://pentagrama.org.br/livros/gnosis-religiao-interior/)** · Imagem sem camada textual · 8 folhas. Obter original integral antes do EPUB completo; amostra não resolve a obra.
- **L064 [Jacob Boehme - Pensamentos](https://pentagrama.org.br/produto/jacob-boehme-pensamentos-2/)** · Imagem sem camada textual · 10 folhas. Obter original integral antes do EPUB completo; amostra não resolve a obra.
- **L017 [No caminho do Santo Graal](https://pentagrama.org.br/livros/no-caminho-do-santo-graal/)** · Texto extraível sem predomínio de imagem · 9 folhas. Obter original integral antes do EPUB completo; amostra não resolve a obra.
- **L063 [O caminho universal](https://pentagrama.org.br/produto/o-caminho-universal/)** · Texto extraível sem predomínio de imagem · 11 folhas. Obter original integral antes do EPUB completo; amostra não resolve a obra.
- **L057 [O Evangelho da Verdade e O Evangelho de Maria - O conhecimento que ilumina](https://pentagrama.org.br/produto/o-evangelho-da-verdade-e-o-evangelho-de-maria-o-conhecimento-que-ilumina/)** · Texto extraível sem predomínio de imagem · 9 folhas. Obter original integral antes do EPUB completo; amostra não resolve a obra.
- **L043 [O evangelho dos doze santos](https://pentagrama.org.br/produto/o-evangelho-dos-doze-santos-2/)** · Texto extraível sem predomínio de imagem · 36 folhas. Usar candidato integral interno após cotejo/aceite; não converter a amostra pública como livro.
- **L060 [O Graal e a Rosacruz](https://pentagrama.org.br/produto/o-graal-e-rosacruz/)** · Imagem sem camada textual · 15 folhas. Obter original integral antes do EPUB completo; amostra não resolve a obra.
- **L066 [O livro de Mirdad](https://pentagrama.org.br/produto/o-livro-de-mirdad/)** · Texto extraível sem predomínio de imagem · 11 folhas. Obter original integral antes do EPUB completo; amostra não resolve a obra.
- **L058 [O livro secreto de João: O evangelho apócrifo de João](https://pentagrama.org.br/produto/o-livro-secreto-de-joao-o-evangelho-apocrifo-de-joao/)** · Imagem sem camada textual · 9 folhas. Obter original integral antes do EPUB completo; amostra não resolve a obra.
- **L056 [Os animais dos mistérios](https://pentagrama.org.br/produto/os-animais-dos-misterios/)** · Texto extraível sem predomínio de imagem · 9 folhas. Obter original integral antes do EPUB completo; amostra não resolve a obra.
- **L059 [Paracelso - Sua filosofia e sua medicina atemporais](https://pentagrama.org.br/produto/paracelso-sua-filosofia-e-sua-medicina-atemporais/)** · Digitalização com camada textual/OCR · 12 folhas. Obter original integral antes do EPUB completo; amostra não resolve a obra.
- **L015 [Reveille! (Desperta!)](https://pentagrama.org.br/livros/reveille-desperta/)** · Texto extraível sem predomínio de imagem · 20 folhas. Obter original integral antes do EPUB completo; amostra não resolve a obra.
- **L006 [Rosa-Cruzes ontem e hoje](https://pentagrama.org.br/livros/rosa-cruzes-ontem-e-hoje/)** · Imagem sem camada textual · 12 folhas. Obter original integral antes do EPUB completo; amostra não resolve a obra.
- **L062 [Sete vozes falam](https://pentagrama.org.br/produto/sete-vozes-falam/)** · Texto extraível sem predomínio de imagem · 12 folhas. Obter original integral antes do EPUB completo; amostra não resolve a obra.

### Integral com duplicação: 1

- **L024 [A Gnosis original egípcia, tomo 4](https://pentagrama.org.br/produto/gnosis-original-egipcia-tomo-4-ebook/)** · Digitalização com camada textual/OCR · 236 folhas. Preservar fonte e corrigir duplicação 150–151 na cópia editorial; revisar OCR e referência de XXVIII.

### Miolo integral: falta capa: 1

- **L052 [Entre o silêncio e a luz: reflexões de uma jornada espiritual](https://pentagrama.org.br/livros/entre-o-silencio-e-a-luz/)** · Texto extraível sem predomínio de imagem · 272 folhas. Recuperar a capa e confirmar metadados; o miolo não está faltante.

### EPUB: 2

- **L002 [Iniciação e libertação](https://pentagrama.org.br/livros/iniciacao-e-libertacao/)** · EPUB existente. Validar EPUB existente (conteúdo, navegação, acessibilidade e leitor); não reconverter de PDF.
- **L003 [Inspirações para um novo tempo](https://pentagrama.org.br/livros/inspiracoes-para-um-novo-tempo/)** · EPUB existente. Validar EPUB existente (conteúdo, navegação, acessibilidade e leitor); não reconverter de PDF.

### Integral: verificação estrutural: 39

- **L050 [A Busca da Nova Consciência](https://pentagrama.org.br/livros/a-busca-da-nova-consciencia/)** · Texto extraível sem predomínio de imagem · 83 folhas. Extrair e estruturar texto; revisar fontes/caracteres, notas, imagens, navegação e acessibilidade.
- **L028 [A Fraternidade de Shamballa](https://pentagrama.org.br/produto/fraternidade-de-shamballa-ebook/)** · Digitalização com camada textual/OCR · 98 folhas. Preferir fonte editorial; se indisponível, revisar OCR página a página e reconstruir estrutura.
- **L022 [A Fraternidade Mundial da Rosa-Cruz](https://pentagrama.org.br/produto/fraternidade-mundial-da-rosa-cruz-ebook/)** · Texto extraível sem predomínio de imagem · 58 folhas. Extrair e estruturar texto; revisar fontes/caracteres, notas, imagens, navegação e acessibilidade.
- **L035 [A Gnose em sua atual manifestação](https://pentagrama.org.br/produto/gnose-em-sua-atual-manifestacao-ebook/)** · Texto extraível sem predomínio de imagem · 290 folhas. Extrair e estruturar texto; revisar fontes/caracteres, notas, imagens, navegação e acessibilidade.
- **L030 [A Gnosis Chinesa](https://pentagrama.org.br/produto/a-gnosis-chinesa-ebook/)** · Texto extraível sem predomínio de imagem · 498 folhas. Extrair e estruturar texto; revisar fontes/caracteres, notas, imagens, navegação e acessibilidade.
- **L069 [A Gnosis original egípcia, tomo 1](https://pentagrama.org.br/produto/gnosis-original-egipcia-tomo-1/)** · Cópia restrita: fonte editorial necessária · 262 folhas. Solicitar fonte editorial autorizada e utilizável; não remover proteções.
- **L023 [A Gnosis original egípcia, tomo 2](https://pentagrama.org.br/produto/gnosis-original-egipcia-tomo-2-ebook/)** · Digitalização com camada textual/OCR · 354 folhas. Preferir fonte editorial; se indisponível, revisar OCR página a página e reconstruir estrutura.
- **L029 [A Gnosis universal](https://pentagrama.org.br/produto/a-gnosis-universal-ebook/)** · Digitalização com camada textual/OCR · 225 folhas. Preferir fonte editorial; se indisponível, revisar OCR página a página e reconstruir estrutura.
- **L008 [A grande revolução](https://pentagrama.org.br/livros/a-grande-revolucao/)** · Texto extraível sem predomínio de imagem · 178 folhas. Extrair e estruturar texto; revisar fontes/caracteres, notas, imagens, navegação e acessibilidade.
- **L034 [A luz do mundo](https://pentagrama.org.br/produto/luz-do-mundo-ebook/)** · Texto extraível sem predomínio de imagem · 90 folhas. Extrair e estruturar texto; revisar fontes/caracteres, notas, imagens, navegação e acessibilidade.
- **L020 [A senda libertadora da Rosa-Cruz](https://pentagrama.org.br/livros/a-senda-libertadora-da-rosa-cruz/)** · Texto extraível sem predomínio de imagem · 130 folhas. Extrair e estruturar texto; revisar fontes/caracteres, notas, imagens, navegação e acessibilidade.
- **L031 [A Tríplice Aliança da Luz](https://pentagrama.org.br/produto/triplice-alianca-da-luz-ebook/)** · Texto extraível sem predomínio de imagem · 72 folhas. Extrair e estruturar texto; revisar fontes/caracteres, notas, imagens, navegação e acessibilidade.
- **L021 [A veste-de-luz do novo homem](https://pentagrama.org.br/produto/veste-de-luz-do-novo-homem-ebook/)** · Texto extraível sem predomínio de imagem · 66 folhas. Extrair e estruturar texto; revisar fontes/caracteres, notas, imagens, navegação e acessibilidade.
- **L004 [Caos Exterior, Despertar Interior](https://pentagrama.org.br/livros/caos-exterior-despertar-interior/)** · Texto extraível sem predomínio de imagem · 418 folhas. Extrair e estruturar texto; revisar fontes/caracteres, notas, imagens, navegação e acessibilidade.
- **L014 [Christianopolis](https://pentagrama.org.br/livros/christianopolis/)** · Digitalização com camada textual/OCR · 121 folhas. Preferir fonte editorial; se indisponível, revisar OCR página a página e reconstruir estrutura.
- **L012 [Filosofia elementar da Rosacruz moderna](https://pentagrama.org.br/livros/filosofia-elementar-da-rosacruz-moderna/)** · Digitalização com camada textual/OCR · 235 folhas. Preferir fonte editorial; se indisponível, revisar OCR página a página e reconstruir estrutura.
- **L025 [Histórias do roseiral](https://pentagrama.org.br/produto/historias-do-roseiral-ebook/)** · Texto extraível sem predomínio de imagem · 232 folhas. Extrair e estruturar texto; revisar fontes/caracteres, notas, imagens, navegação e acessibilidade.
- **L044 [Iniciação. Iluminação. Libertação.](https://pentagrama.org.br/produto/iniciacao-iluminacao-libertacao-ebook/)** · Texto extraível sem predomínio de imagem · 31 folhas. Extrair e estruturar texto; revisar fontes/caracteres, notas, imagens, navegação e acessibilidade.
- **L026 [João Ultimonascido](https://pentagrama.org.br/produto/joao-ultimonascido-ebook/)** · Texto extraível sem predomínio de imagem · 33 folhas. Extrair e estruturar texto; revisar fontes/caracteres, notas, imagens, navegação e acessibilidade.
- **L039 [Não há espaço vazio](https://pentagrama.org.br/produto/nao-ha-espaco-vazio-ebook/)** · Digitalização com camada textual/OCR · 82 folhas. Preferir fonte editorial; se indisponível, revisar OCR página a página e reconstruir estrutura.
- **L045 [O caminho da Rosa-Cruz nos dias atuais](https://pentagrama.org.br/produto/o-caminho-da-rosa-cruz-nos-dias-atuais/)** · Texto extraível sem predomínio de imagem · 34 folhas. Extrair e estruturar texto; revisar fontes/caracteres, notas, imagens, navegação e acessibilidade.
- **L007 [O chamado da Fraternidade da Rosa-Cruz](https://pentagrama.org.br/livros/o-chamado-da-fraternidade-da-rosa-cruz/)** · Cópia restrita: fonte editorial necessária · 462 folhas. Solicitar fonte editorial autorizada e utilizável; não remover proteções.
- **L036 [O mistério da vida e da morte](https://pentagrama.org.br/produto/o-misterio-da-vida-e-da-morte-ebook/)** · Texto extraível sem predomínio de imagem · 96 folhas. Escolher entre integral 2006 publicado e digital 2017 interno; cotejar edição antes de converter.
- **L032 [O mistério das bem-aventuranças](https://pentagrama.org.br/produto/o-misterio-das-bem-aventurancas-ebook/)** · Digitalização com camada textual/OCR · 104 folhas. Preferir fonte editorial; se indisponível, revisar OCR página a página e reconstruir estrutura.
- **L037 [O mistério iniciático cristão: Dei gloria intacta](https://pentagrama.org.br/produto/o-misterio-iniciatico-cristao-dei-gloria-intacta-ebook/)** · Texto extraível sem predomínio de imagem · 239 folhas. Extrair e estruturar texto; revisar fontes/caracteres, notas, imagens, navegação e acessibilidade.
- **L018 [O novo caduceu de Mercúrio](https://pentagrama.org.br/livros/o-novo-caduceu-de-mercurio/)** · Texto extraível sem predomínio de imagem · 74 folhas. Extrair e estruturar texto; revisar fontes/caracteres, notas, imagens, navegação e acessibilidade.
- **L047 [O novo homem](https://pentagrama.org.br/produto/o-novo-homem/)** · Texto extraível sem predomínio de imagem · 385 folhas. Extrair e estruturar texto; revisar fontes/caracteres, notas, imagens, navegação e acessibilidade.
- **L016 [O novo sinal](https://pentagrama.org.br/livros/o-novo-sinal/)** · Texto extraível sem predomínio de imagem · 164 folhas. Extrair e estruturar texto; revisar fontes/caracteres, notas, imagens, navegação e acessibilidade.
- **L033 [O Nuctemeron de Apolônio de Tiana](https://pentagrama.org.br/produto/o-nuctemeron-de-apolonio-de-tiana-ebook/)** · Texto extraível sem predomínio de imagem · 162 folhas. Extrair e estruturar texto; revisar fontes/caracteres, notas, imagens, navegação e acessibilidade.
- **L040 [O remédio universal](https://pentagrama.org.br/produto/o-remedio-universal-ebook/)** · Texto extraível sem predomínio de imagem · 74 folhas. Extrair e estruturar texto; revisar fontes/caracteres, notas, imagens, navegação e acessibilidade.
- **L027 [O selo da renovação](https://pentagrama.org.br/produto/o-selo-da-renovacao-ebook/)** · Texto extraível sem predomínio de imagem · 104 folhas. Extrair e estruturar texto; revisar fontes/caracteres, notas, imagens, navegação e acessibilidade.
- **L010 [O Verbo Vivente](https://pentagrama.org.br/livros/o-verbo-vivente/)** · Texto extraível sem predomínio de imagem · 256 folhas. Extrair e estruturar texto; revisar fontes/caracteres, notas, imagens, navegação e acessibilidade.
- **L038 [Os mistérios gnósticos da Pistis Sophia](https://pentagrama.org.br/produto/os-misterios-gnosticos-da-pistis-sophia-ebook/)** · Texto extraível sem predomínio de imagem · 320 folhas. Extrair e estruturar texto; revisar fontes/caracteres, notas, imagens, navegação e acessibilidade.
- **L046 [Os Sete Raios do Espírito e a transformação da vida humana](https://pentagrama.org.br/produto/os-sete-raios-do-espirito-e-transformacao-da-vida-humana/)** · Texto extraível sem predomínio de imagem · 63 folhas. Extrair e estruturar texto; revisar fontes/caracteres, notas, imagens, navegação e acessibilidade.
- **L019 [Os sinais poderosos do conselho de Deus](https://pentagrama.org.br/livros/os-sinais-poderosos-do-conselho-de-deus/)** · Texto extraível sem predomínio de imagem · 58 folhas. Extrair e estruturar texto; revisar fontes/caracteres, notas, imagens, navegação e acessibilidade.
- **L001 [Rosacruz Áurea: Uma Escola Iniciática para o século XXI](https://pentagrama.org.br/livros/rosacruz-aurea-uma-escola-iniciatica-para-o-seculo-xxi/)** · Texto extraível sem predomínio de imagem · 180 folhas. Extrair e estruturar texto; revisar fontes/caracteres, notas, imagens, navegação e acessibilidade.
- **L051 [Saúde e Espiritualidade: A Cura](https://pentagrama.org.br/livros/saude-e-espiritualidade-a-cura/)** · Texto extraível sem predomínio de imagem · 65 folhas. Extrair e estruturar texto; revisar fontes/caracteres, notas, imagens, navegação e acessibilidade.
- **L011 [Transfiguração](https://pentagrama.org.br/livros/transfiguracao/)** · Texto extraível sem predomínio de imagem · 64 folhas. Extrair e estruturar texto; revisar fontes/caracteres, notas, imagens, navegação e acessibilidade.
- **L048 [Transfiguração e Transmutação](https://pentagrama.org.br/produto/transfiguracao-e-transmutacao/)** · Texto extraível sem predomínio de imagem · 37 folhas. Extrair e estruturar texto; revisar fontes/caracteres, notas, imagens, navegação e acessibilidade.
