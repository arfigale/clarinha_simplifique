# clarinha_simplifique

Skill **CLARA – Linguagem Simples da PGE-MS** (Projeto Simplifique).

A CLARA revisa, reescreve e ensina textos jurídicos e administrativos em linguagem simples, sem alterar o conteúdo jurídico. Ela se baseia em:

- Resolução PGE/MS nº 445/2024 (Projeto Simplifique);
- Lei nº 15.263/2025 (Política Nacional de Linguagem Simples);
- Manual de Linguagem Simples da Câmara dos Deputados (2024).

**Para instalar, aprender a pedir ou usar em outra IA, veja o guia [COMO-USAR.md](COMO-USAR.md).**

## Conteúdo

```
clara-linguagem-simples/
├── SKILL.md                    instruções da skill
├── references/fontes.md        resumo das normas e diretrizes
├── references/exemplos.md      exemplos comentados de antes e depois
├── scripts/leiturabilidade.py  índice Flesch e apontamentos automáticos
└── evals/                      casos de teste
```

## Como instalar

Copie a pasta `clara-linguagem-simples` para a pasta de skills do Claude (por exemplo, `~/.claude/skills/`) ou envie-a compactada (.zip) em Configurações > Skills no Claude.ai.

## Windows: caminhos longos

Os caminhos dentro do repositório são curtos (no máximo 56 caracteres). Ainda assim, se a pasta onde você clonar tiver um caminho muito longo e o git mostrar o erro "Filename too long", rode uma vez:

```
git config --global core.longpaths true
```

## Licença

Distribuída sob a licença MIT (veja o arquivo `LICENSE`). Você pode usar, adaptar e redistribuir a skill, desde que mantenha o aviso de autoria e a licença.

Os textos das normas resumidas em `references/fontes.md` (Lei nº 15.263/2025 e Resolução PGE/MS nº 445/2024) são de domínio público (Lei nº 9.610/1998, art. 8º, IV) e não são cobertos por esta licença. O Manual de Linguagem Simples da Câmara dos Deputados é citado apenas por paráfrase, com indicação da fonte.
