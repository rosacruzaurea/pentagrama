# Qualidade do texto: preparação para EPUB

Conferência técnica de 22/12/2026. [Pendências](FALTANTES.md) · [Inventário e método](ACERVO-EPUB.md) · [CSV por livro](ACERVO-EPUB.csv).

## Resposta direta

**Sim: ter texto selecionável não prova que o PDF seja integral, nem que a cópia resulte em texto correto e bem organizado.**

- Dos 44 PDFs com texto extraível sem predomínio de imagem, **13 são amostras/parciais**.
- Dos 9 PDFs de imagem com camada textual/OCR, **1 é amostra**. Assim, **14 dos 53 PDFs com texto efetivamente extraído nesta rodada são parciais**. Os 3 PDFs com cópia restrita não foram extraídos nem incluídos nesse denominador.
- Um livro integral pode trazer palavras divididas, cabeçalhos e rodapés misturados, letras perdidas, símbolos mal mapeados e OCR errado. A imagem pode parecer correta enquanto o texto extraído apresenta defeitos.

## Escopo e achados da extração

Dos 62 PDFs de livros, 59 tiveram extração integral de todas as folhas por PyMuPDF: 53 retornaram texto e 6 não retornaram texto. Os 3 com cópia restrita foram preservados sem extração. Os 2 EPUBs existentes e as 5 fichas sem arquivo não entram no teste de cópia de PDF.

- **50 dos 53 PDFs textuais** apresentam sequências de palavra, hífen/quebra e continuação na linha seguinte. A ocorrência é real, mas não significa erro editorial: pode ser hifenização de composição ou hífen pertencente à palavra, nome ou URL.
- **2 PDFs** apresentam caracteres de controle/substituição: L001 tem 543 ocorrências de U+008E/U+008F em 154 folhas; L031 tem 18 caracteres de controle nas folhas 3–5. Comparações visuais e com um segundo extrator confirmaram os exemplos abaixo.
- **14 PDFs** contêm caracteres Unicode de uso privado. O glifo precisa ser identificado antes de mapear para caracteres portáveis; a ocorrência isolada não prova palavra errada.
- **13 PDFs** contêm ligaturas Unicode, como “ﬁ”. São caracteres válidos, não erros por si; normalização e testes de busca podem ser necessários.
- **11 PDFs** acionaram uma triagem de letras isoladas em pelo menos uma folha. É apenas uma lista de páginas para inspeção: índices, iniciais, poemas e fórmulas também podem disparar o sinal. Não contabilizado como erro confirmado.

A preparação pede conferência da estrutura e, conforme o layout, reconstrução de parágrafos. Não foi certificada transcrição perfeita de nenhum livro. Indicador ausente não elimina palavras coladas, erros de OCR com letras válidas, omissões ou ordem incorreta.

## Exemplos cotejados com a página visual

As comparações abaixo mostram representações diferentes, **não são alterações aplicadas aos livros**. “Folha” é a posição no PDF; página impressa é indicada separadamente.

1. **L001, Rosacruz Áurea: Uma Escola Iniciática para o século XXI, folha 177.** A página mostra “Geográfica”. PyMuPDF extrai `Geográ[U+008E]ca`; Poppler extrai `Geográ ca`. O texto existe, mas parte das letras não é recuperada corretamente. Não basta eliminar o caractere estranho: isso perderia conteúdo.
2. **L004, Caos Exterior, Despertar Interior, folha 406 / página impressa 405.** A página separa `funda-` / `mental` entre linhas. Os dois extratores preservam a quebra; para texto corrido, a palavra correspondente é “fundamental”. O número do rodapé aparece no início da extração simples, embora esteja no fim da página visual. Isso exemplifica contaminação da cópia por elementos de paginação, não erro doutrinário.
3. **L008, A grande revolução, folha 21 / página impressa 20.** O travessão visual corresponde ao caractere de uso privado U+F6DE na extração; ambos os extratores o preservam como uso privado. A mesma folha apresenta ligaturas e palavras separadas por hífen discricionário de fim de linha. Mapear símbolos e normalizar texto exige cotejo, não remoção indiscriminada.
4. **L029, A Gnosis universal, folha 113.** A conferência estrutural de 22/12 identificou título da carta XI presente na imagem e ausente na extração. Essa evidência é reutilizada pelo mesmo hash; não representa nova leitura completa da obra. Um OCR aparentemente legível ainda pode omitir títulos.

5. **L031, A Tríplice Aliança da Luz, folha 3.** O título e o nome da autora estão legíveis visualmente, mas PyMuPDF retorna códigos de controle e símbolos incompatíveis; Poppler retorna caracteres de substituição. O alerta de controle foi localizado nas folhas 3–5; não se afirma que todo o corpo apresente o mesmo defeito.

**Cuidado com hífens:** “bem-” / “sucedidos” não deve virar “bemsucedidos”. A triagem também encontra sobrenomes e URLs divididos. Recomposição precisa respeitar o texto, não aplicar uma substituição global de hífen e quebra.

## Método e limitações

- Mesmos arquivos e hashes do inventário, sem OCR novo, conversão, edição ou retirada de proteção.
- Extração bruta em todas as folhas, contagem de hifens no fim de linha, ligaturas, caracteres de controle C0/C1, substituição U+FFFD e uso privado. Triagem de fragmentação: mais de 80 palavras na folha e mais de 5% de tokens de uma letra, descontadas letras comuns de artigos/conjunções e alguns numerais romanos. Trata-se de heurística técnica, não taxa de erro do livro.
- Comparação visual seletiva de quatro folhas (L001/177, L004/406, L008/21 e L031/3) e extração independente por Poppler nessas mesmas folhas. O exemplo L029 reutiliza a conferência estrutural anterior do mesmo dia. Não confundir saída de ferramenta com transcrição certificada.
- O ensaio reproduz extração de texto, **não um teste de Ctrl+C/Ctrl+V em todos os leitores de PDF**. O resultado varia por aplicativo; os exemplos mostram risco real, não uma previsão idêntica para cada leitor.
- Ordem de leitura, parágrafos, tabelas, notas, citações, títulos ausentes e correção semântica de cada palavra não foram validados integralmente. Isso exige cotejo editorial página a página antes de aceitar o EPUB.
- Separar correções de OCR/extração de atualizações ortográficas, gramaticais ou conceituais. Manter fonte, texto extraído e registro antes/depois, com revisão humana. Nenhuma correção de conteúdo foi aplicada nesta análise.

## Painel por livro

O CSV contém os 69 registros, inclusive os não testáveis. Abaixo, os 53 PDFs que retornaram texto. “Hifens” conta ocorrências em fim de linha, não erros. “Controle” soma controle/substituição; “Privados” conta uso privado; “Ligaturas” conta caracteres válidos que podem exigir normalização. Integralidade e representação continuam separadas no inventário.

| ID e livro | Integralidade | Hifens | Controle | Privados | Ligaturas |
|---|---|---:|---:|---:|---:|
| L001 [Rosacruz Áurea: Uma Escola Iniciática para o século XXI](https://pentagrama.org.br/livros/rosacruz-aurea-uma-escola-iniciatica-para-o-seculo-xxi/) | Integral: verificação estrutural | 15 | 543 | 0 | 0 |
| L004 [Caos Exterior, Despertar Interior](https://pentagrama.org.br/livros/caos-exterior-despertar-interior/) | Integral: verificação estrutural | 2333 | 0 | 0 | 0 |
| L008 [A grande revolução](https://pentagrama.org.br/livros/a-grande-revolucao/) | Integral: verificação estrutural | 710 | 0 | 100 | 454 |
| L009 [Do castigo da alma](https://pentagrama.org.br/livros/do-castigo-da-alma/) | Amostra/parcial confirmado | 43 | 0 | 0 | 0 |
| L010 [O Verbo Vivente](https://pentagrama.org.br/livros/o-verbo-vivente/) | Integral: verificação estrutural | 780 | 0 | 99 | 589 |
| L011 [Transfiguração](https://pentagrama.org.br/livros/transfiguracao/) | Integral: verificação estrutural | 111 | 0 | 0 | 0 |
| L012 [Filosofia elementar da Rosacruz moderna](https://pentagrama.org.br/livros/filosofia-elementar-da-rosacruz-moderna/) | Integral: verificação estrutural | 1583 | 0 | 0 | 0 |
| L014 [Christianopolis](https://pentagrama.org.br/livros/christianopolis/) | Integral: verificação estrutural | 478 | 0 | 0 | 0 |
| L015 [Reveille! (Desperta!)](https://pentagrama.org.br/livros/reveille-desperta/) | Amostra/parcial confirmado | 62 | 0 | 0 | 0 |
| L016 [O novo sinal](https://pentagrama.org.br/livros/o-novo-sinal/) | Integral: verificação estrutural | 643 | 0 | 93 | 472 |
| L017 [No caminho do Santo Graal](https://pentagrama.org.br/livros/no-caminho-do-santo-graal/) | Amostra/parcial confirmado | 19 | 0 | 0 | 0 |
| L018 [O novo caduceu de Mercúrio](https://pentagrama.org.br/livros/o-novo-caduceu-de-mercurio/) | Integral: verificação estrutural | 214 | 0 | 30 | 117 |
| L019 [Os sinais poderosos do conselho de Deus](https://pentagrama.org.br/livros/os-sinais-poderosos-do-conselho-de-deus/) | Integral: verificação estrutural | 125 | 0 | 13 | 94 |
| L020 [A senda libertadora da Rosa-Cruz](https://pentagrama.org.br/livros/a-senda-libertadora-da-rosa-cruz/) | Integral: verificação estrutural | 322 | 0 | 0 | 0 |
| L050 [A Busca da Nova Consciência](https://pentagrama.org.br/livros/a-busca-da-nova-consciencia/) | Integral: verificação estrutural | 7 | 0 | 0 | 0 |
| L049 [A Confessio da Fraternidade da Rosacruz](https://pentagrama.org.br/produto/confessio-da-fraternidade-da-rosacruz-2/) | Amostra/parcial confirmado | 60 | 0 | 0 | 0 |
| L028 [A Fraternidade de Shamballa](https://pentagrama.org.br/produto/fraternidade-de-shamballa-ebook/) | Integral: verificação estrutural | 354 | 0 | 0 | 0 |
| L022 [A Fraternidade Mundial da Rosa-Cruz](https://pentagrama.org.br/produto/fraternidade-mundial-da-rosa-cruz-ebook/) | Integral: verificação estrutural | 177 | 0 | 25 | 104 |
| L035 [A Gnose em sua atual manifestação](https://pentagrama.org.br/produto/gnose-em-sua-atual-manifestacao-ebook/) | Integral: verificação estrutural | 1081 | 0 | 43 | 678 |
| L030 [A Gnosis Chinesa](https://pentagrama.org.br/produto/a-gnosis-chinesa-ebook/) | Integral: verificação estrutural | 1653 | 0 | 267 | 1025 |
| L023 [A Gnosis original egípcia, tomo 2](https://pentagrama.org.br/produto/gnosis-original-egipcia-tomo-2-ebook/) | Integral: verificação estrutural | 1879 | 0 | 0 | 0 |
| L024 [A Gnosis original egípcia, tomo 4](https://pentagrama.org.br/produto/gnosis-original-egipcia-tomo-4-ebook/) | Integral com duplicação | 929 | 0 | 0 | 0 |
| L029 [A Gnosis universal](https://pentagrama.org.br/produto/a-gnosis-universal-ebook/) | Integral: verificação estrutural | 808 | 0 | 0 | 0 |
| L034 [A luz do mundo](https://pentagrama.org.br/produto/luz-do-mundo-ebook/) | Integral: verificação estrutural | 266 | 0 | 32 | 171 |
| L031 [A Tríplice Aliança da Luz](https://pentagrama.org.br/produto/triplice-alianca-da-luz-ebook/) | Integral: verificação estrutural | 474 | 18 | 5 | 0 |
| L021 [A veste-de-luz do novo homem](https://pentagrama.org.br/produto/veste-de-luz-do-novo-homem-ebook/) | Integral: verificação estrutural | 21 | 0 | 0 | 0 |
| L065 [Algumas palavras do mais profundo do ser](https://pentagrama.org.br/produto/algumas-palavras-do-mais-profundo-do-ser/) | Amostra/parcial confirmado | 0 | 0 | 0 | 3 |
| L054 [As núpcias alquímicas de Christian Rosenkreuz I](https://pentagrama.org.br/produto/as-nupcias-alquimicas-de-christian-rosenkreuz-i/) | Amostra/parcial confirmado | 22 | 0 | 0 | 0 |
| L055 [As núpcias alquímicas de Christian Rosenkreuz II](https://pentagrama.org.br/produto/as-nupcias-alquimicas-de-christian-rosenkreuz-ii/) | Amostra/parcial confirmado | 22 | 0 | 0 | 0 |
| L052 [Entre o silêncio e a luz: reflexões de uma jornada espiritual](https://pentagrama.org.br/livros/entre-o-silencio-e-a-luz/) | Miolo integral: falta capa | 892 | 0 | 0 | 0 |
| L025 [Histórias do roseiral](https://pentagrama.org.br/produto/historias-do-roseiral-ebook/) | Integral: verificação estrutural | 384 | 0 | 0 | 0 |
| L044 [Iniciação. Iluminação. Libertação.](https://pentagrama.org.br/produto/iniciacao-iluminacao-libertacao-ebook/) | Integral: verificação estrutural | 0 | 0 | 0 | 0 |
| L026 [João Ultimonascido](https://pentagrama.org.br/produto/joao-ultimonascido-ebook/) | Integral: verificação estrutural | 233 | 0 | 0 | 0 |
| L039 [Não há espaço vazio](https://pentagrama.org.br/produto/nao-ha-espaco-vazio-ebook/) | Integral: verificação estrutural | 305 | 0 | 0 | 0 |
| L045 [O caminho da Rosa-Cruz nos dias atuais](https://pentagrama.org.br/produto/o-caminho-da-rosa-cruz-nos-dias-atuais/) | Integral: verificação estrutural | 0 | 0 | 0 | 0 |
| L063 [O caminho universal](https://pentagrama.org.br/produto/o-caminho-universal/) | Amostra/parcial confirmado | 31 | 0 | 0 | 0 |
| L057 [O Evangelho da Verdade e O Evangelho de Maria - O conhecimento que ilumina](https://pentagrama.org.br/produto/o-evangelho-da-verdade-e-o-evangelho-de-maria-o-conhecimento-que-ilumina/) | Amostra/parcial confirmado | 48 | 0 | 0 | 0 |
| L043 [O evangelho dos doze santos](https://pentagrama.org.br/produto/o-evangelho-dos-doze-santos-2/) | Amostra/parcial confirmado | 45 | 0 | 6 | 48 |
| L066 [O livro de Mirdad](https://pentagrama.org.br/produto/o-livro-de-mirdad/) | Amostra/parcial confirmado | 27 | 0 | 0 | 0 |
| L036 [O mistério da vida e da morte](https://pentagrama.org.br/produto/o-misterio-da-vida-e-da-morte-ebook/) | Integral: verificação estrutural | 343 | 0 | 0 | 0 |
| L032 [O mistério das bem-aventuranças](https://pentagrama.org.br/produto/o-misterio-das-bem-aventurancas-ebook/) | Integral: verificação estrutural | 320 | 0 | 0 | 0 |
| L037 [O mistério iniciático cristão: Dei gloria intacta](https://pentagrama.org.br/produto/o-misterio-iniciatico-cristao-dei-gloria-intacta-ebook/) | Integral: verificação estrutural | 1428 | 0 | 0 | 0 |
| L047 [O novo homem](https://pentagrama.org.br/produto/o-novo-homem/) | Integral: verificação estrutural | 1031 | 0 | 5 | 0 |
| L033 [O Nuctemeron de Apolônio de Tiana](https://pentagrama.org.br/produto/o-nuctemeron-de-apolonio-de-tiana-ebook/) | Integral: verificação estrutural | 496 | 0 | 65 | 316 |
| L040 [O remédio universal](https://pentagrama.org.br/produto/o-remedio-universal-ebook/) | Integral: verificação estrutural | 227 | 0 | 0 | 0 |
| L027 [O selo da renovação](https://pentagrama.org.br/produto/o-selo-da-renovacao-ebook/) | Integral: verificação estrutural | 372 | 0 | 25 | 208 |
| L056 [Os animais dos mistérios](https://pentagrama.org.br/produto/os-animais-dos-misterios/) | Amostra/parcial confirmado | 12 | 0 | 0 | 0 |
| L038 [Os mistérios gnósticos da Pistis Sophia](https://pentagrama.org.br/produto/os-misterios-gnosticos-da-pistis-sophia-ebook/) | Integral: verificação estrutural | 57 | 0 | 0 | 0 |
| L046 [Os Sete Raios do Espírito e a transformação da vida humana](https://pentagrama.org.br/produto/os-sete-raios-do-espirito-e-transformacao-da-vida-humana/) | Integral: verificação estrutural | 13 | 0 | 0 | 0 |
| L059 [Paracelso - Sua filosofia e sua medicina atemporais](https://pentagrama.org.br/produto/paracelso-sua-filosofia-e-sua-medicina-atemporais/) | Amostra/parcial confirmado | 32 | 0 | 0 | 0 |
| L051 [Saúde e Espiritualidade: A Cura](https://pentagrama.org.br/livros/saude-e-espiritualidade-a-cura/) | Integral: verificação estrutural | 12 | 0 | 0 | 0 |
| L062 [Sete vozes falam](https://pentagrama.org.br/produto/sete-vozes-falam/) | Amostra/parcial confirmado | 14 | 0 | 0 | 0 |
| L048 [Transfiguração e Transmutação](https://pentagrama.org.br/produto/transfiguracao-e-transmutacao/) | Integral: verificação estrutural | 6 | 0 | 0 | 0 |

## Próxima ação editorial

1. Obter o original integral dos parciais; texto limpo de uma amostra não produz livro completo.
2. Preferir fonte editorial estruturada quando disponível. Se só houver PDF, extrair mantendo vínculo com cada folha, mapear caracteres, recompor parágrafos e retirar apenas elementos de paginação identificados.
3. Nos PDFs de imagem/OCR, cotejar a transcrição com todas as páginas, incluindo títulos e notas que a extração pode omitir.
4. Preservar transcrição de referência e listar cada mudança de conteúdo antes/depois; distinguir mudanças de apresentação.
5. Validar texto e estrutura no EPUB final, inclusive busca, notas, sumário, imagens, navegação e acessibilidade. Só então submeter ao aceite editorial.
