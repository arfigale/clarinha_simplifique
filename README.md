# clarinha_simplifique

Skill **CLARA – Linguagem Simples da PGE-MS** (Projeto Simplifique).

A CLARA revisa, reescreve e ensina textos jurídicos e administrativos em linguagem simples, sem alterar o conteúdo jurídico. Ela se baseia em:

- Resolução PGE/MS nº 445/2024 (Projeto Simplifique);
- Lei nº 15.263/2025 (Política Nacional de Linguagem Simples);
- Manual de Linguagem Simples da Câmara dos Deputados (2024).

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
