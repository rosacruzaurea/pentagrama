# Acervo prioritário: fechamento técnico

Conferência de 30/12/2026. **35 dos 37 prioritários têm PDF textual e EPUB disponíveis para revisão no staging; os dois restantes aguardam fonte utilizável.** DOCX de texto e pacotes editáveis estão arquivados por obra/versão, separados dos originais e das extrações brutas. O restante do acervo fica fora desta etapa.

[PR #13](https://github.com/rosacruzaurea/pentagrama/pull/13) · [Staging](https://rosacruzaurea.github.io/pentagrama-staging/livros/) · [Cadastro principal](ACERVO-EPUB.csv) · [Campos e manutenção](ACERVO-CAMPOS.md)

## Estado de publicação

- Fonte do artefato conferido: `e6fa9f2d3f173e7b1e8ff08def3c6a84d3e39a80`.
- Staging: `4fdc2db649b461df9415f6c308d777c3e4f66f31`; [deploy 52857196636](https://github.com/rosacruzaurea/pentagrama-staging/actions/runs/52857196636) concluído.
- Este fechamento acrescenta documentação e concilia o CSV, sem modificar o artefato publicado. O commit documental posterior não exige outro deploy de arquivos idênticos.
- PR aberto, sem merge. Base de produção `2af9a896947b12121d9c55ff57113629a7494ee7` preservada na conferência. Não houve publicação em produção neste lote.
- As rotas existentes foram preservadas; os novos downloads e alterações por obra estão nos registros abaixo. Esta atualização final não acrescenta, altera ou remove URLs do site.

## Conferência geral

- 35/35 conjuntos locais: PDF de referência, EPUB, DOCX e fonte editável localizados; hashes conciliados com cadastro, arquivo e destinos publicados; integridade ZIP dos editáveis conferida.
- 35 EPUBs: ZIP/XML, metadados, ordem de leitura, recursos e destinos locais verificados novamente; 1.515 recursos e 10.814 links examinados.
- Relatórios de leitura completa em três tamanhos e de regeneração dos pacotes reconciliados com as versões atuais. Inspeções visuais anteriores por obra permanecem evidências delimitadas, não uma nova revisão integral de todas as páginas.
- 108 URLs com HTTP 200, tipo e hash correspondentes: PDF, EPUB e página de cada um dos 35 livros, mais os três destinos de Reveille. Os 693 arquivos do artefato de staging coincidem com o candidato gerado.
- Cadastro: 72 obras/tomos, 60 campos, 69 registros do catálogo e três externos. Dados históricos e decisões humanas preservados; regeneração idempotente. Há 38 obras com EPUB registrado: 35 deste lote, duas preexistentes e Reveille. Um piloto adicional não conta como obra completa.
- Arquivo local: 164 versões PDF, 164 DOCX de extração ou ficha e 204 apoios, distribuídos por 72 obras; 825 vínculos locais conferidos. Estes números contam versões e apoios, não 164 livros distintos.

## Pendências e limites

1. **L007, O chamado da Fraternidade da Rosa-Cruz, e L069, A Gnosis original egípcia, tomo 1:** aguardam fonte com extração utilizável. Não foram convertidos nem contados como entregues; restrições preservadas.
2. **L052, Entre o silêncio e a luz:** miolo de 272 folhas sem capa externa; frase interrompida na página 232 da fonte preservada e sinalizada, sem complemento conjectural. Rosto/expediente indicam 2025 e CIP indica 2024. Autor individual não identificado nos créditos inspecionados; não foi atribuída autoria coletiva para preencher o campo.
3. Capas externas ausentes e defeitos das fontes também constam em outros registros. Por exemplo, Verbo Vivente, Transfiguração, Novo Sinal, Novo Caduceu, Selo da Renovação e Tríplice Aliança têm ressalvas de capa. Gnosis IV conserva duplicação e divergências de paginação; Gnosis universal conserva leituras danificadas; Sinais poderosos e Confessio têm divergências de ISBN. Consultar as ressalvas próprias, não presumir que todas as fontes estejam editorialmente completas.
4. **Reveille Rev3** é uma prova pré-existente disponibilizada para revisão, fora da contagem dos 35 novos EPUBs. Homologação e divulgação definitiva continuam pendentes; a proposta J1 não foi aplicada silenciosamente à Rev3.
5. Não foi feita revisão linguística geral, modernização sistemática da grafia ou homologação editorial humana. Correções de transcrição e comparação automatizada não equivalem a revisão de português. Não houve segunda revisão independente por outro modelo neste fechamento.
6. EPUBCheck, abertura dos DOCX em Word/Writer e do CSV em Excel/Calc não executados. Os testes estruturais locais não certificam compatibilidade universal. A página web não recebeu nova inspeção visual neste fechamento: navegador configurado indisponível. Renderizações dos EPUBs são evidências distintas da interface web e de testes em aparelhos físicos.
7. Fontes editáveis derivadas não são os originais editoriais da editora. Estarem arquivadas não confirma posse de arquivos de produção originais.

## Mapa das 35 entregas

Folhas PDF indicam extensão do exemplar selecionado, não paginação impressa nem certificação de integralidade editorial.

| ID | Obra e prévia | Folhas PDF | Evidências e ressalvas |
|---|---|---:|---|
| L028 | [A Fraternidade de Shamballa](https://rosacruzaurea.github.io/pentagrama-staging/produto/fraternidade-de-shamballa-ebook/) | 98 | [Registro](SHAMBALLA-FORMATOS.md) |
| L039 | [Não há espaço vazio](https://rosacruzaurea.github.io/pentagrama-staging/produto/nao-ha-espaco-vazio-ebook/) | 82 | [Registro](NAO-HA-ESPACO-VAZIO-FORMATOS.md) |
| L036 | [O mistério da vida e da morte](https://rosacruzaurea.github.io/pentagrama-staging/produto/o-misterio-da-vida-e-da-morte-ebook/) | 96 | [Registro](MISTERIO-VIDA-MORTE-FORMATOS.md) |
| L032 | [O mistério das bem-aventuranças](https://rosacruzaurea.github.io/pentagrama-staging/produto/o-misterio-das-bem-aventurancas-ebook/) | 104 | [Registro](MISTERIO-BEM-AVENTURANCAS-FORMATOS.md) |
| L037 | [O mistério iniciático cristão: Dei gloria intacta](https://rosacruzaurea.github.io/pentagrama-staging/produto/o-misterio-iniciatico-cristao-dei-gloria-intacta-ebook/) | 239 | [Registro](DEI-GLORIA-FORMATOS.md) |
| L023 | [A Gnosis original egípcia, tomo 2](https://rosacruzaurea.github.io/pentagrama-staging/produto/gnosis-original-egipcia-tomo-2-ebook/) | 354 | [Registro](GNOSIS-II-FORMATOS.md) |
| L024 | [A Gnosis original egípcia, tomo 4](https://rosacruzaurea.github.io/pentagrama-staging/produto/gnosis-original-egipcia-tomo-4-ebook/) | 236 | [Registro](GNOSIS-IV-FORMATOS.md) |
| L001 | [Rosacruz Áurea: Uma Escola Iniciática para o século XXI](https://rosacruzaurea.github.io/pentagrama-staging/livros/rosacruz-aurea-uma-escola-iniciatica-para-o-seculo-xxi/) | 180 | [Registro](ROSACRUZ-AUREA-FORMATOS.md) |
| L004 | [Caos Exterior, Despertar Interior](https://rosacruzaurea.github.io/pentagrama-staging/livros/caos-exterior-despertar-interior/) | 418 | [Registro](CAOS-EXTERIOR-FORMATOS.md) |
| L008 | [A grande revolução](https://rosacruzaurea.github.io/pentagrama-staging/livros/a-grande-revolucao/) | 178 | [Registro](GRANDE-REVOLUCAO-FORMATOS.md) |
| L010 | [O Verbo Vivente](https://rosacruzaurea.github.io/pentagrama-staging/livros/o-verbo-vivente/) | 256 | [Registro](VERBO-VIVENTE-FORMATOS.md) |
| L011 | [Transfiguração](https://rosacruzaurea.github.io/pentagrama-staging/livros/transfiguracao/) | 64 | [Registro](TRANSFIGURACAO-FORMATOS.md) |
| L012 | [Filosofia elementar da Rosacruz moderna](https://rosacruzaurea.github.io/pentagrama-staging/livros/filosofia-elementar-da-rosacruz-moderna/) | 235 | [Registro](FILOSOFIA-ELEMENTAR-FORMATOS.md) |
| L014 | [Christianopolis](https://rosacruzaurea.github.io/pentagrama-staging/livros/christianopolis/) | 121 | [Registro](CHRISTIANOPOLIS-FORMATOS.md) |
| L016 | [O novo sinal](https://rosacruzaurea.github.io/pentagrama-staging/livros/o-novo-sinal/) | 164 | [Registro](NOVO-SINAL-FORMATOS.md) |
| L018 | [O novo caduceu de Mercúrio](https://rosacruzaurea.github.io/pentagrama-staging/livros/o-novo-caduceu-de-mercurio/) | 74 | [Registro](NOVO-CADUCEU-FORMATOS.md) |
| L019 | [Os sinais poderosos do conselho de Deus](https://rosacruzaurea.github.io/pentagrama-staging/livros/os-sinais-poderosos-do-conselho-de-deus/) | 58 | [Registro](SINAIS-PODEROSOS-FORMATOS.md) |
| L020 | [A senda libertadora da Rosa-Cruz](https://rosacruzaurea.github.io/pentagrama-staging/livros/a-senda-libertadora-da-rosa-cruz/) | 130 | [Registro](SENDA-LIBERTADORA-FORMATOS.md) |
| L021 | [A veste-de-luz do novo homem](https://rosacruzaurea.github.io/pentagrama-staging/produto/veste-de-luz-do-novo-homem-ebook/) | 66 | [Registro](VESTE-DE-LUZ-FORMATOS.md) |
| L022 | [A Fraternidade Mundial da Rosa-Cruz](https://rosacruzaurea.github.io/pentagrama-staging/produto/fraternidade-mundial-da-rosa-cruz-ebook/) | 58 | [Registro](FRATERNIDADE-MUNDIAL-FORMATOS.md) |
| L027 | [O selo da renovação](https://rosacruzaurea.github.io/pentagrama-staging/produto/o-selo-da-renovacao-ebook/) | 104 | [Registro](SELO-RENOVACAO-FORMATOS.md) |
| L029 | [A Gnosis universal](https://rosacruzaurea.github.io/pentagrama-staging/produto/a-gnosis-universal-ebook/) | 225 | [Registro](GNOSIS-UNIVERSAL-FORMATOS.md) |
| L030 | [A Gnosis Chinesa](https://rosacruzaurea.github.io/pentagrama-staging/produto/a-gnosis-chinesa-ebook/) | 498 | [Registro](GNOSIS-CHINESA-FORMATOS.md) |
| L031 | [A Tríplice Aliança da Luz](https://rosacruzaurea.github.io/pentagrama-staging/produto/triplice-alianca-da-luz-ebook/) | 72 | [Registro](TRIPLICE-ALIANCA-FORMATOS.md) |
| L033 | [O Nuctemeron de Apolônio de Tiana](https://rosacruzaurea.github.io/pentagrama-staging/produto/o-nuctemeron-de-apolonio-de-tiana-ebook/) | 162 | [Registro](NUCTEMERON-FORMATOS.md) |
| L034 | [A luz do mundo](https://rosacruzaurea.github.io/pentagrama-staging/produto/luz-do-mundo-ebook/) | 90 | [Registro](LUZ-DO-MUNDO-FORMATOS.md) |
| L035 | [A Gnose em sua atual manifestação](https://rosacruzaurea.github.io/pentagrama-staging/produto/gnose-em-sua-atual-manifestacao-ebook/) | 290 | [Registro](GNOSE-ATUAL-FORMATOS.md) |
| L038 | [Os mistérios gnósticos da Pistis Sophia](https://rosacruzaurea.github.io/pentagrama-staging/produto/os-misterios-gnosticos-da-pistis-sophia-ebook/) | 320 | [Registro](PISTIS-SOPHIA-FORMATOS.md) |
| L040 | [O remédio universal](https://rosacruzaurea.github.io/pentagrama-staging/produto/o-remedio-universal-ebook/) | 74 | [Registro](REMEDIO-UNIVERSAL-FORMATOS.md) |
| L046 | [Os Sete Raios do Espírito e a transformação da vida humana](https://rosacruzaurea.github.io/pentagrama-staging/produto/os-sete-raios-do-espirito-e-transformacao-da-vida-humana/) | 63 | [Registro](SETE-RAIOS-FORMATOS.md) |
| L047 | [O novo homem](https://rosacruzaurea.github.io/pentagrama-staging/produto/o-novo-homem/) | 385 | [Registro](NOVO-HOMEM-FORMATOS.md) |
| L049 | [A Confessio da Fraternidade da Rosacruz](https://rosacruzaurea.github.io/pentagrama-staging/produto/confessio-da-fraternidade-da-rosacruz-2/) | 100 | [Registro](CONFESSIO-FORMATOS.md) |
| L050 | [A Busca da Nova Consciência](https://rosacruzaurea.github.io/pentagrama-staging/livros/a-busca-da-nova-consciencia/) | 83 | [Registro](BUSCA-CONSCIENCIA-FORMATOS.md) |
| L051 | [Saúde e Espiritualidade: A Cura](https://rosacruzaurea.github.io/pentagrama-staging/livros/saude-e-espiritualidade-a-cura/) | 65 | [Registro](SAUDE-CURA-FORMATOS.md) |
| L052 | [Entre o silêncio e a luz: reflexões de uma jornada espiritual](https://rosacruzaurea.github.io/pentagrama-staging/livros/entre-o-silencio-e-a-luz/) | 272 | [Registro](ENTRE-SILENCIO-LUZ-FORMATOS.md) |

## Próxima decisão

A equipe editorial pode revisar as provas e consolidar correções por obra/versão. Publicação em produção, tratamento dos dois bloqueios e conversões fora do recorte dependem das respectivas fontes e de nova decisão. Não há segunda fase automática. Atualizar a mesma linha do CSV quando houver nova entrega ou parecer, preservando os campos históricos e o vínculo entre versão e evidência.
