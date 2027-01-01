# Contexto técnico

## Candidato atual: versões de leitura com capas

[Escopo e verificações](docs/EDICOES-LEITURA.md): 35 EPUBs e 46 PDFs conferidos, avisos técnicos fora da leitura pública e capas configuradas onde disponíveis. Capa de Entre o silêncio e a luz pendente. PR/staging, sem merge ou produção. Os marcos abaixo descrevem etapas anteriores.

## Estado vigente do lote prioritário

[Conferência geral concluída](docs/ACERVO-PRIORITARIOS-FECHAMENTO.md): 35/37 com PDF textual e EPUB em staging; L007/L069 aguardam fonte utilizável. DOCX/editáveis arquivados. PR #13 permanece aberto, sem merge/produção. As descrições de fases abaixo são históricas quando divergirem deste fechamento. Próxima etapa: revisão editorial humana, não conversão automática de outros livros.

- Stack: HTML/CSS/JavaScript, geração com Python 3.12+; sem backend ou banco.
- Produção: `main` → GitHub Actions → `site/` → https://pentagrama.org.br/.
- Staging: repositório `pentagrama-staging`, branch `gh-pages`, raiz; artefato com base `/pentagrama-staging`, `noindex` e sem domínio próprio.
- Filtro de revistas: rótulos combinam ano civil e editorial quando comprovados nos títulos; números não são extrapolados. Valores/URLs continuam usando o ano civil.
- Conteúdo: 70 registros de livros, 124 revistas, 7 páginas institucionais e seleção de 8 artigos LOGON de 2026. Seleção editorial manual.
- Identidade: branco, dourado `#B18400`, Glegoo, faixa rosa/azul; referência visual de 2026 registrada em `content/blog-logon.json` e `content/site.json`.
- Fontes de edição: `content/`, `tools/build.py`, `tools/blog.py`, `tools/seo.py`, `site/assets/`. Build e checks no README.
- Fluxo: branch → PR → staging → revisão → merge; somente o merge publica em produção. PRs e Actions são a fonte do estado de integração/deploy.
- Recuperação: reverter o commit pertinente por PR e republicar o artefato; não requer restauração de banco.
- Limites editoriais: disponibilidade de arquivo não comprova integralidade ou edição. Há exemplares amostrais e vínculos que ainda precisam de cotejo; consultar `docs/FALTANTES.md` e `content/missing-publications.json`.
- SEO: canonicals, metadados estruturados, sitemaps de páginas/PDFs e pesquisa Google opcional. Procedimento de comprovação no Search Console em [SEO](docs/SEO.md); rastreabilidade não comprova indexação.
- Busca no conteúdo: mecanismo público configurado em `content/search.json`, resultados reais via callback seguro, sem liberar eval. [Configuração e limites](docs/BUSCA-CONTEUDO.md). Demo retirada. Português do Brasil observado na prévia pública. Anúncios/Nonprofit e compatibilidade completa de CSP permanecem sujeitos a homologação do painel externo.
- Busca local: limite de 300 caracteres no HTML, na leitura de URL e no processamento; índice normalizado por carregamento e deduplicação de termos. Testes de regressão em `tools/catalog-search.test.mjs` e `tools/search-browser-check.mjs`.
- Limites de teste: Chrome desktop/mobile simulado; Safari/iOS e dispositivos físicos não homologados.

Mudanças por versão: [CHANGELOG.md](CHANGELOG.md). Evidências transitórias ficam fora da árvore versionada; não registrar conversas, nomes de solicitantes ou histórico de execução aqui.

## Acesso ao Lectio

A página inicial inclui o JPG original `site/assets/lectio-banner.jpg` abaixo da Fênix, com a mesma largura total da página, fora do contêiner de conteúdo, em link nativo para `/lectio/`. Mantém a proporção 1280 × 606 sem corte, com dimensões declaradas, descrição alternativa e foco por teclado, sem legenda adicional. CSS restrito à classe do banner; não depende de JavaScript.

`tools/lectio.py` gera `/lectio/` para o destino fixo `https://lectio.apppentagramapublicacoes.workers.dev/`. Redirecionamento HTML via meta refresh, não HTTP 301/302, com link manual sem JavaScript e sem envio de referrer, parâmetros ou fragmentos. Nenhum ajuste de DNS, domínio, app externo ou navegação principal. Página intermediária sem indexação e fora dos sitemaps; destino externo indicado como canonical. Mudança sujeita ao fluxo de PR/revisão antes da produção.

## Candidato SEO

Autoria Book derivada do catálogo em `tools/seo.py`; critérios e relação completa em [REVISAO-AUTORIA](docs/REVISAO-AUTORIA.md). 62 registros elegíveis, oito preservados sem autor estruturado. Sem alterações de rotas, PDFs ou conteúdo visível.

Complemento de interface no mesmo candidato: ícones SVG locais nas redes sociais, com aria-label/title e destinos preservados. Sem novas dependências ou páginas.

## Cadastro principal do acervo

[docs/ACERVO-EPUB.csv](docs/ACERVO-EPUB.csv) é o controle principal, com 72 registros e campos separados por identidade, exemplares, formatos e revisão. [Campos e atualização](docs/ACERVO-CAMPOS.md). `python3 tools/check_acervo.py` valida o CSV. Atualizar por obra/versão a cada entrada ou entrega; preservar as datas do inventário público. Caminhos privados e fontes de trabalho ficam fora do repositório.

## Inventário editorial para EPUB

Conferência de 22/12/2026: [pendências](docs/FALTANTES.md), [método/inventário](docs/ACERVO-EPUB.md) e [CSV](docs/ACERVO-EPUB.csv). Distingue faltantes, amostras, imagem sem texto, imagem com OCR, edição/capa e fontes com restrição. Apenas documentação de planejamento; PDFs, EPUBs, catálogo, rotas e produção preservados. Conversão e publicação exigem etapas próprias.

Atualização editorial de 29/12: o mesmo controle de pendências/CSV distingue o inventário público datado das reconstruções internas, provas recebidas e fila de revisão. Arquivar uma nova versão não substitui um download nem encerra automaticamente a pendência.

Análise complementar: [qualidade de texto/extração](docs/QUALIDADE-TEXTO.md). O arquivo `content/missing-publications.json` permanece como registro histórico de disponibilidade, não como controle atual de preparação EPUB.

## Candidato: metadados de PDFs

29 PDFs com títulos corrigidos, sem alterar URLs, páginas ou diagramação. Nove protegidos permanecem intactos. [Escopo, verificação, hashes e pendências](docs/PDF-METADADOS.md). Revisão por PR e staging; produção depende de merge autorizado.

## Candidato: reconstruções integrais

PR13 ampliado com as provas verificadas de Shamballa, Não há espaço vazio, O mistério da vida e da morte, O mistério das bem-aventuranças, Dei gloria intacta, Gnosis II e Gnosis IV, com atualização do controle existente do acervo. [Escopo, limites e hashes](docs/PDF-RECONSTRUCOES.md). Somente PDFs/documentação, sem alteração de URLs ou HTML; revisão em staging, sem produção antes de merge autorizado.

## Reveille Rev3

[Prova recebida e limites](docs/REVEILLE-REV3.md): PDF e EPUB incorporados ao candidato para revisão; publicação em staging conferida no recibo de cada entrega. Sem homologação histórica ou merge.

## Shamballa: formatos para revisão

[PDF v2 e EPUB integral](docs/SHAMBALLA-FORMATOS.md), com errata rastreável de um acento, navegação e provas de leitura verificadas. A revisão de formatos amplia o lote inicial dos sete PDFs; mantém as URLs existentes e acrescenta o EPUB. Controle de publicação no CSV, aceite editorial e produção separados.

## Não há espaço vazio: formatos para revisão

[EPUB integral](docs/NAO-HA-ESPACO-VAZIO-FORMATOS.md) derivado da fonte cotejada, sem mudar PDF/DOCX. Navegação, notas e leitura em três tamanhos verificadas. Cadastro e aviso editorial atualizados; PR/staging não equivalem a aceite editorial ou produção.

## O mistério da vida e da morte: formatos para revisão

[PDF v2 e EPUB integral](docs/MISTERIO-VIDA-MORTE-FORMATOS.md), com ordem textual corrigida por cotejo da folha 76; aparência preservada. EPUB integral verificado, DOCX sincronizado e fontes arquivadas. Aceite editorial e produção continuam separados.

## O mistério das bem-aventuranças: formatos para revisão

[PDF v2 e EPUB integral](docs/MISTERIO-BEM-AVENTURANCAS-FORMATOS.md), acento corrigido por cotejo da folha 58, DOCX sincronizado e fontes arquivadas. Aceite editorial e produção continuam separados.

## Dei gloria intacta: EPUB para revisão

[EPUB integral](docs/DEI-GLORIA-FORMATOS.md), fonte cotejada de 2003; PDF e DOCX anteriores preservados. Três notas, índice e leitura ampliada verificados. Editáveis arquivados; uma grafia histórica pendente de decisão editorial. Sem produção.

## Gnosis II: EPUB para revisão

[EPUB integral](docs/GNOSIS-II-FORMATOS.md) da fonte cotejada de 1986; PDF/DOCX preservados. Texto completo, 11 notas, índice e leitura ampliada verificados. Editáveis arquivados; ressalvas históricas e revisão humana pendentes. Sem produção.

## Gnosis IV: EPUB para revisão

[EPUB integral](docs/GNOSIS-IV-FORMATOS.md) da fonte cotejada de 1991; PDF/DOCX preservados. Texto completo, dez notas, índice e leitura ampliada verificados. Editáveis arquivados; duplicação de páginas, ressalvas históricas e revisão humana pendentes. Sem produção.

## Rosacruz Áurea: formatos integrais para revisão

[PDF textual e EPUB](docs/ROSACRUZ-AUREA-FORMATOS.md), edição de 2025. Mapeamento corrigido sem alteração visual, texto estruturado e navegação verificados. Editáveis arquivados; sem revisão linguística geral ou aceite editorial. Produção intacta.

## Caos exterior, despertar interior: EPUB para revisão

[EPUB integral](docs/CAOS-EXTERIOR-FORMATOS.md) da edição de 2021; PDF textual e DOCX bruto anteriores preservados. Texto, notas, sumário e imagens verificados; novo DOCX estruturado e editáveis arquivados. Inspeção visual amostral, sem revisão linguística geral ou aceite editorial. Produção intacta.

## A grande revolução: formatos para revisão

[EPUB integral](docs/GRANDE-REVOLUCAO-FORMATOS.md) da edição de 2011; PDF original e DOCX bruto preservados. Extração conciliada, notas, sumário e glossário verificados. DOCX estruturado e fontes arquivados. Inspeção visual amostral, sem revisão linguística geral ou aceite editorial. Produção intacta.

## O Verbo Vivente: formatos para revisão

[PDF textual e EPUB integral](docs/VERBO-VIVENTE-FORMATOS.md) da edição de 2006; 185 letras recuperadas no mapeamento, aparência de 256 folhas preservada. DOCX e fontes arquivados, leitura em três tamanhos e regeneração verificadas. Fonte sem capa externa; sem revisão linguística geral ou aceite editorial. Produção intacta.

## Transfiguração: formatos para revisão

[PDF textual e EPUB integral](docs/TRANSFIGURACAO-FORMATOS.md) da segunda edição de 2003. Autoria corrigida, 64 folhas preservadas; DOCX/fontes arquivados, leitura em três tamanhos e regeneração verificadas. Fonte sem capa externa; revisão humana pendente. Produção intacta.

## Filosofia elementar: formatos para revisão

[PDF recomposto e EPUB integral](docs/FILOSOFIA-ELEMENTAR-FORMATOS.md) da quinta edição de 2003, 235 folhas cotejadas. DOCX/fontes arquivados, leitura em três tamanhos e regeneração verificadas. Redação e grafia preservadas; revisão editorial humana pendente. Sem produção.

## Christianopolis: formatos para revisão

[PDF recomposto e EPUB integral](docs/CHRISTIANOPOLIS-FORMATOS.md), edição de 1985, 121 folhas cotejadas. DOCX/fontes arquivados, leitura em três tamanhos e regeneração verificadas. Redação e grafia preservadas; revisão editorial humana pendente. Sem produção.

## O novo sinal: formatos para revisão

[PDF textual e EPUB integral](docs/NOVO-SINAL-FORMATOS.md) da edição de 2014; 180 letras recuperadas no mapeamento, aparência de 164 folhas preservada. DOCX e fontes arquivados, leitura em três tamanhos e regeneração verificadas. Fonte sem capa externa; erros impressos preservados e sinalizados. Sem revisão linguística geral, aceite editorial ou produção.

## O novo caduceu de Mercúrio: formatos para revisão

[PDF textual e EPUB integral](docs/NOVO-CADUCEU-FORMATOS.md) da edição de 2013; 63 letras recuperadas no mapeamento, aparência de 74 folhas preservada. DOCX e fontes arquivados, leitura em três tamanhos e regeneração verificadas. Fonte sem capa externa; erros impressos preservados e sinalizados. Sem revisão linguística geral, aceite editorial ou produção.

## Os sinais poderosos: formatos para revisão

[PDF recomposto e EPUB integral](docs/SINAIS-PODEROSOS-FORMATOS.md) da edição de 2010; 58 folhas com fontes livres substitutas, original preservado. DOCX e fontes arquivados, leitura em três tamanhos e regeneração verificadas. ISBNs divergentes e erros impressos preservados e sinalizados. Sem revisão linguística geral, aceite editorial ou produção.

## A senda libertadora: formatos para revisão

[PDF recomposto e EPUB integral](docs/SENDA-LIBERTADORA-FORMATOS.md) da edição de 2012; 130 folhas com fontes livres substitutas, original preservado. DOCX e fontes arquivados, leitura em três tamanhos e regeneração verificadas. Grafias impressas preservadas e sinalizadas. Sem revisão linguística geral, aceite editorial ou produção.

## A veste-de-luz: formatos para revisão

[PDF restaurado e EPUB integral](docs/VESTE-DE-LUZ-FORMATOS.md) da edição eBook de 2017. 52 restaurações confirmadas; 66 folhas e fontes originais preservadas fora das linhas corrigidas. DOCX/fontes arquivados, leitura em três tamanhos e regeneração verificadas. Falhas impressas restantes sinalizadas. Sem revisão linguística geral, aceite editorial ou produção.

## A Fraternidade Mundial: formatos para revisão

[PDF recomposto e EPUB integral](docs/FRATERNIDADE-MUNDIAL-FORMATOS.md), edição de 2010, 58 folhas. DOCX e fontes arquivados; texto completo em três tamanhos e regeneração verificados. Original intacto; datas conflitantes e erros impressos sinalizados. Sem revisão linguística geral, homologação ou produção.

## O selo da renovação: formatos para revisão

[PDF textual corrigido e EPUB integral](docs/SELO-RENOVACAO-FORMATOS.md), 2ª edição de 2011, 104 folhas. DOCX e fontes arquivados. Aparência do PDF, leitura integral em três layouts e regeneração EPUB/DOCX verificadas. Fonte sem capa externa; divergências impressas preservadas para revisão humana. Sem produção.

## A Gnosis universal: formatos para revisão

[PDF recomposto e EPUB integral](docs/GNOSIS-UNIVERSAL-FORMATOS.md), edição de 1985, 225 folhas cotejadas. DOCX/fontes arquivados, leitura em três tamanhos e regeneração verificadas. Redação e grafia preservadas; danos e dúvidas da fonte registrados. Revisão editorial humana pendente. Sem produção.

## A Gnosis Chinesa: formatos para revisão

[EPUB integral](docs/GNOSIS-CHINESA-FORMATOS.md) da edição de 2010; PDF original de 498 folhas preservado. Extrações conciliadas, leitura em três tamanhos e regeneração verificadas. DOCX bruto/estruturado e fontes arquivados. Inspeção visual amostral, sem revisão linguística geral ou aceite editorial. Produção intacta.

## A Tríplice Aliança da Luz: formatos para revisão

[PDF textual e EPUB integral](docs/TRIPLICE-ALIANCA-FORMATOS.md), edição de 2014,72 folhas sem capa externa. DOCX/editáveis arquivados; leitura em três tamanhos e regeneração verificadas. Sem revisão linguística geral ou aceite editorial; produção intacta.

## O Nuctemeron de Apolônio de Tiana: formatos para revisão

[PDF textual preservado e EPUB integral](docs/NUCTEMERON-FORMATOS.md); DOCX e fontes arquivados. Revisão técnica não é revisão linguística ou aprovação editorial. Sem produção.

## A luz do mundo: formatos para revisão

[PDF textual preservado e EPUB integral](docs/LUZ-DO-MUNDO-FORMATOS.md); DOCX e fontes arquivados. Revisão técnica não é revisão linguística ou aprovação editorial. Sem produção.

## A Gnose em sua atual manifestação: formatos para revisão

[PDF textual preservado e EPUB integral](docs/GNOSE-ATUAL-FORMATOS.md); DOCX e fontes arquivados. Revisão técnica não é revisão linguística ou aprovação editorial. Sem produção.

## Os mistérios gnósticos da Pistis Sophia: formatos para revisão

[PDF textual e EPUB integral](docs/PISTIS-SOPHIA-FORMATOS.md); DOCX e fontes arquivados. Revisão técnica não é revisão linguística ou aprovação editorial. Sem produção.

## O remédio universal: formatos para revisão

[PDF textual e EPUB integral](docs/REMEDIO-UNIVERSAL-FORMATOS.md); DOCX e fontes arquivados. Revisão técnica não é revisão linguística ou aprovação editorial. Sem produção.

## Os Sete Raios do Espírito e a transformação da vida humana: formatos para revisão

[PDF textual e EPUB integral](docs/SETE-RAIOS-FORMATOS.md); DOCX e fontes arquivados. Revisão técnica não é revisão linguística ou aprovação editorial. Sem produção.

## O novo homem: formatos para revisão

[PDF textual e EPUB integral](docs/NOVO-HOMEM-FORMATOS.md); DOCX e fontes arquivados. Revisão técnica não é revisão linguística ou aprovação editorial. Sem produção.

## A Confessio da Fraternidade da Rosacruz: formatos para revisão

[PDF textual e EPUB integral](docs/CONFESSIO-FORMATOS.md); DOCX e fontes arquivados. Revisão técnica não é revisão linguística ou aprovação editorial. Sem produção.

## A Busca da Nova Consciência: formatos para revisão

[PDF textual e EPUB integral](docs/BUSCA-CONSCIENCIA-FORMATOS.md); DOCX e fontes arquivados. Revisão técnica não é revisão linguística ou aprovação editorial. Sem produção.

## Saúde e Espiritualidade: A Cura: formatos para revisão

[PDF textual e EPUB integral](docs/SAUDE-CURA-FORMATOS.md); DOCX e fontes arquivados. Revisão técnica não é revisão linguística ou aprovação editorial. Sem produção.

## Entre o silêncio e a luz: reflexões de uma jornada espiritual: formatos para revisão

[PDF textual e EPUB do miolo sem capa](docs/ENTRE-SILENCIO-LUZ-FORMATOS.md); DOCX e fontes arquivados. Revisão técnica não é revisão linguística ou aprovação editorial. Sem produção.
