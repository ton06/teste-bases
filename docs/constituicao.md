# Constituição de teste-bases

- Versão: 1.0.0
- Ratificada em: 2026-12-24
- Última emenda: 2026-12-24

## Princípios

### 1. Só a biblioteca padrão

O código roda em Python 3.12 ou mais novo, sem instalar nada.

Motivo: qualquer pessoa clona e usa.

### 2. Dinheiro é inteiro

Todo valor é guardado e calculado em centavos inteiros. `float` nunca entra em conta de dinheiro.

Motivo: a soma das partes precisa bater com o total.

### 3. Regra nova chega com teste

Toda regra de negócio tem teste em `unittest`, e todos passam antes do PR.

Motivo: o teste é a prova de que a regra vale.

## Portões de qualidade

- `python3 -m unittest` passando.
- Revisão por quem não implementou.
- Nenhum segredo, endereço interno ou dado pessoal no git.

## Repositórios do sistema

| Nome curto | Papel | URL |
| --- | --- | --- |
| teste-bases | ferramenta de linha de comando | <https://github.com/ton06/teste-bases> |

## Governança

- Quem pode emendar: quem mantém o repositório.
- Como: PR que altere este arquivo.

## Histórico

- 1.0.0 (2026-12-24): versão inicial.
