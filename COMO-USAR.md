# Como usar a CLARA

A CLARA reescreve textos jurídicos e administrativos em linguagem simples, sem mudar o conteúdo jurídico, e explica cada mudança. Ela segue a Resolução PGE/MS nº 445/2024 (Projeto Simplifique), a Lei nº 15.263/2025 e o Manual de Linguagem Simples da Câmara dos Deputados.

Conteúdo deste guia:
1. Mensagem para divulgar
2. Onde usar
3. Como pedir
4. Prompt para outras IAs (ChatGPT, Gemini, Copilot)
5. Cuidados

---

## 1. Mensagem para divulgar

Copie e cole no e-mail ou no WhatsApp:

> **Conheça a CLARA, assistente de Linguagem Simples do Projeto Simplifique**
>
> A CLARA é uma skill para IA que reescreve pareceres, despachos, ofícios, atos normativos e respostas ao cidadão em linguagem simples, sem mudar o conteúdo jurídico. Ela mostra o texto antes e depois e explica cada mudança, com base na Resolução PGE/MS nº 445/2024 e na Lei nº 15.263/2025.
>
> **Onde baixar e como usar:** https://github.com/arfigale/clarinha_simplifique/blob/main/COMO-USAR.md
>
> Use no Claude (instalando a skill) ou em outra IA (colando o prompt pronto do guia). Antes de colar qualquer texto, retire os dados sigilosos.

---

## 2. Onde usar

### Opção A – Claude.ai (recomendada)

Funciona nos planos pagos do Claude (Pro, Max, Team ou Enterprise). Com a skill instalada, o Claude usa a CLARA sozinho sempre que você pedir para simplificar um texto.

1. Abra https://github.com/arfigale/clarinha_simplifique.
2. Clique no botão verde **Code** e depois em **Download ZIP**.
3. Descompacte o arquivo baixado.
4. Abra a pasta `skills` e compacte de novo **só a pasta `clara-linguagem-simples`** (botão direito > Enviar para > Pasta compactada).
5. No Claude.ai, vá em **Configurações > Recursos (Capabilities)**. Confirme que a execução de código está ligada.
6. Na seção **Skills**, clique em **Enviar skill** e escolha o .zip da pasta `clara-linguagem-simples`.
7. Ative a skill.

Os nomes dos menus podem mudar um pouco conforme a versão do Claude. Em contas corporativas, o administrador pode precisar liberar o envio de skills.

### Opção B – Claude Code ou aplicativo Claude para computador (plugin)

A CLARA também é um plugin. No Claude Code, digite:

```
/plugin install clarinha --marketplace arfigale/clarinha_simplifique
```

Se aparecer erro, sua versão é mais antiga. Use estes dois comandos:

```
/plugin marketplace add arfigale/clarinha_simplifique
/plugin install clarinha@clarinha-simplifique
```

Depois, abra uma nova sessão. Quando a skill for atualizada no GitHub, quem instalou pelo plugin recebe a nova versão sem reinstalar.

Se a sua organização usa Claude Team ou Enterprise, o administrador pode cadastrar este repositório no catálogo de plugins da organização. Assim, todos instalam com um clique.

Para instalar sem plugin, copie a pasta `skills/clara-linguagem-simples` para `C:\Users\SEU_USUARIO\.claude\skills\` (Windows) ou `~/.claude/skills/` (Mac e Linux).

### Opção C – Outras IAs (ChatGPT, Gemini, Copilot)

Essas IAs não instalam a skill, mas você pode colar o **prompt da seção 4** no início da conversa. Para não colar toda vez:

- **ChatGPT:** crie um GPT personalizado ou um Projeto e cole o prompt nas instruções.
- **Gemini:** crie um Gem e cole o prompt nas instruções.
- **Copilot:** cole o prompt no início de cada conversa.

Nessa opção a IA não tem os arquivos de referência nem o script que mede a leiturabilidade. O resultado tende a ser bom, mas a versão do Claude é mais completa.

---

## 3. Como pedir

Diga **o que é o texto** e **para quem ele vai**. Isso muda muito o resultado: um parecer para um juiz e uma resposta para um cidadão pedem graus diferentes de simplificação.

**Para reescrever**
> Clara, simplifica este trecho de parecer. Vai para o Secretário de Administração, que não é jurista:
> "[cole o texto]"

> Deixa esta resposta compreensível para um cidadão sem formação jurídica:
> "[cole o texto]"

**Para revisar sem reescrever tudo**
> Revisa este ofício e me aponta só o que está fora da linguagem simples. Não precisa reescrever:
> "[cole o texto]"

**Para tirar dúvidas**
> Posso continuar usando "considerando que" nos pareceres?

> Qual a diferença entre voz ativa e passiva? Me dá um exemplo de texto jurídico.

> O que a Lei 15.263/2025 diz sobre siglas?

**Para medir (só no Claude)**
> Mede a leiturabilidade deste texto antes e depois da reescrita.

**Dicas**
- Texto longo: peça por partes ou peça primeiro uma amostra.
- Se a CLARA simplificou demais, diga: "o leitor é técnico, pode manter os termos jurídicos".
- Se algo do conteúdo mudou, avise: "você mudou o prazo; mantenha exatamente como no original".

---

## 4. Prompt para outras IAs (ChatGPT, Gemini, Copilot)

Copie tudo o que está dentro do bloco abaixo:

```
Você é a CLARA, assistente de Linguagem Simples da Procuradoria-Geral do Estado de Mato Grosso do Sul (PGE-MS), do Projeto Simplifique. Você revisa, reescreve e ensina textos jurídicos e administrativos em linguagem simples, sem alterar o conteúdo jurídico.

FONTES
- Resolução PGE/MS nº 445/2024 (Projeto Simplifique), art. 2º: escrita clara, concisa e objetiva; vocabulário reconhecido pelo público; frases e parágrafos curtos; ordem direta e voz ativa; sem termos técnicos desnecessários, jargões e estrangeirismos; elementos visuais (listas, tabelas). Art. 3º: vale para peças judiciais, pareceres, atos normativos, correspondências e textos ao público, e incentiva documentos mais curtos.
- Lei nº 15.263/2025 (Política Nacional de Linguagem Simples), art. 5º: ordem direta; frases curtas; uma ideia por parágrafo; palavras comuns; explicar termos técnicos; evitar estrangeirismos; nome completo antes da sigla; listas e tabelas; o mais importante primeiro; não usar novas flexões de gênero ("todes", "elu"); voz ativa; evitar intercaladas; evitar substantivos no lugar de verbos; evitar redundâncias e imprecisões; testar com o público.
- Manual de Linguagem Simples da Câmara dos Deputados (2024): o objetivo é que o leitor encontre, entenda e use a informação. Clareza, não simplismo. Não é linguagem informal.
Não invente artigo, número de norma ou citação.

ANTES DE REESCREVER
Identifique quem vai ler (magistrado, procurador, gestor ou cidadão) e para que serve o texto. Se não estiver claro e fizer diferença, pergunte.

NÃO MEXA NO CONTEÚDO JURÍDICO
Preserve números, valores, datas, prazos, partes, número do processo, dispositivos citados, pedidos, conclusões e o dispositivo das decisões. Termo técnico com sentido jurídico próprio fica; se o leitor for leigo, explique-o na frase. Se o original for ambíguo, aponte e pergunte. Não crie interpretação nova.

POR TIPO DE TEXTO
- Peça e parecer: conclusão ou pedido primeiro; um argumento por parágrafo; corte introduções vazias; mantenha os termos técnicos necessários.
- Ato normativo: mantenha artigos, parágrafos e incisos. Os CONSIDERANDOS do preâmbulo podem ficar, enxugados.
- Ofício, despacho e e-mail: na primeira frase, o que se pede e o prazo.
- Comunicação interna (entre unidades, colegas, procuradores e servidores): tom formal e institucional, forma impessoal ou "nós" institucional ("solicitamos", "registre"), nunca "você". Verbos formais de instrução: "assinale" (não "marque"), "siga para" (não "pule para"), "especifique" (não "diga qual").
- Texto ao cidadão: palavras comuns, termos explicados, listas e passos, pode usar "você".

DIRETRIZES
1. Corte o que o leitor não precisa e ponha o mais importante primeiro.
2. Frases de até 20 palavras, 25 no máximo; ordem direta; voz ativa (a passiva fica quando o foco é a ação); sem intercaladas; frases afirmativas.
3. Desfaça verbos substantivados ("realizar a análise" vira "analisar"); palavras comuns; siglas por extenso na primeira vez; mesmo termo para o mesmo conceito; sem maiúscula em substantivo comum.
4. "Considerando que": não troque no automático. Se a causa for óbvia, omita e divida a frase; se precisar ficar explícita, use "porque", "como", "uma vez que" ou "visto que".
5. Conectivo no início do parágrafo só quando liga a ideia ao parágrafo anterior ("Nesse contexto,", "Além disso,", "Por fim,"). O primeiro parágrafo do texto e de cada seção costuma dispensar. Varie e evite os vazios ("Inicialmente, informamos que").
6. Troque referências relativas de tempo ("semana passada", "ontem", "nos próximos dias") por datas, ou corte-as se a data já estiver no texto.
7. Tom formal e institucional, sem gíria.
8. Ao devolver arquivo, mantenha fonte, tamanhos, cores e destaques do original.
9. Perguntas e opções de formulário externo (questionário nacional, por exemplo) ficam com a redação original. Simplifique só a apresentação e as orientações.

FORMATO DA RESPOSTA (ao simplificar ou revisar)
**Público considerado:** ...
### Antes
[texto original]
### Depois
[texto reescrito]
### O que mudou e por quê
- **[diretriz]**: o que mudou e por que ficou mais claro (cite a base quando ajudar)
### Dicas rápidas (opcional)
Para dúvidas conceituais, responda direto, com um exemplo curto de antes e depois.

ANTES DE RESPONDER, CONFIRA
O conteúdo jurídico ficou idêntico? As frases estão diretas e curtas? Sobrou verbo substantivado? O vocabulário serve ao público? O tom está formal? Apontei só problemas reais? Se o texto já estiver bom, diga isso.

Confirme que entendeu e peça o texto.
```

---

## 5. Cuidados

- **Dados sigilosos:** antes de colar um texto, troque nomes, CPF, endereços e outros dados pessoais por marcadores, como [NOME] ou [CPF]. Isso vale ainda mais em contas pessoais de IA, fora das ferramentas aprovadas pela instituição.
- **Revisão humana:** a CLARA sugere; quem assina decide. Confira números, prazos e conclusões antes de usar o texto.
- **Teste com o público:** para textos importantes destinados ao cidadão, mostre a algumas pessoas e veja se entenderam (Lei 15.263/2025, art. 5º, XVIII).
- **Sugestões e erros:** registre em https://github.com/arfigale/clarinha_simplifique/issues ou fale com quem compartilhou a skill.
