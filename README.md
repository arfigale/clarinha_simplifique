# clarinha_simplifique

Skill **CLARA – Linguagem Simples da PGE-MS** (Projeto Simplifique).

A CLARA revisa, reescreve e ensina textos jurídicos e administrativos em linguagem simples, sem alterar o conteúdo jurídico. Ela se baseia em:

- Resolução PGE/MS nº 445/2024 (Projeto Simplifique);
- Lei nº 15.263/2025 (Política Nacional de Linguagem Simples);
- Manual de Linguagem Simples da Câmara dos Deputados (2024).

**Para instalar, aprender a pedir ou usar em outra IA, veja o guia [COMO-USAR.md](COMO-USAR.md).**

## Conteúdo

```
.claude-plugin/
├── plugin.json                       descrição do plugin "clarinha"
└── marketplace.json                  transforma o repositório em marketplace
skills/clara-linguagem-simples/
├── SKILL.md                          instruções da skill
├── references/fontes.md              resumo das normas e diretrizes
├── references/exemplos.md            exemplos comentados de antes e depois
├── scripts/leiturabilidade.py        índice Flesch e apontamentos automáticos
└── evals/                            casos de teste
```

## Como instalar

**Claude Code e aplicativo Claude para computador (plugin):**

```
/plugin install clarinha --marketplace arfigale/clarinha_simplifique
```

Em versões mais antigas do Claude Code, use dois comandos:

```
/plugin marketplace add arfigale/clarinha_simplifique
/plugin install clarinha@clarinha-simplifique
```

**Claude.ai (chat no navegador):** compacte a pasta `skills/clara-linguagem-simples` em .zip e envie em Configurações > Recursos > Skills.

O passo a passo completo, inclusive para ChatGPT e Gemini, está em [COMO-USAR.md](COMO-USAR.md).

## Windows: caminhos longos

Os caminhos dentro do repositório são curtos (no máximo 63 caracteres). Ainda assim, se a pasta onde você clonar tiver um caminho muito longo e o git mostrar o erro "Filename too long", rode uma vez:

```
git config --global core.longpaths true
```

## Licença

Distribuída sob a licença MIT (veja o arquivo `LICENSE`). Você pode usar, adaptar e redistribuir a skill, desde que mantenha o aviso de autoria e a licença.

Os textos das normas resumidas em `skills/clara-linguagem-simples/references/fontes.md` (Lei nº 15.263/2025 e Resolução PGE/MS nº 445/2024) são de domínio público (Lei nº 9.610/1998, art. 8º, IV) e não são cobertos por esta licença. O Manual de Linguagem Simples da Câmara dos Deputados é citado apenas por paráfrase, com indicação da fonte.
