# API de Registros dos Atendimentos

Este projeto em desenvolvimento visa criar uma API para armazenar e consultar registros diários de atendimento por MCI (código do cliente).

---

## Visão Geral

A API tem como objetivo facilitar o registro e a consulta de atendimentos diários, oferecendo uma interface simples para navegação entre as funcionalidades principais.

---

## Funcionalidades

### Home

- Página inicial com uma breve descrição da API e área responsável.
- Dois botões que direcionam para as páginas principais:
  - **Registro:** página para inserir novos registros de atendimento.
  - **Consulta:** página para consultar os atendimentos já registrados.

---

### Registro

Formulário para cadastro das informações do atendimento:

**Data** - Preenchida automaticamente com a data do sistema, não editável.
**MCI** - Código numérico do cliente (máximo 9 dígitos, pode conter zeros à esquerda), campo editável.
  - Não permite registros repetidos para o mesmo MCI na mesma data.
  - Se existir mais de um registro no dia para um MCI, as descrições devem ser somadas (concatenadas).
**Descrição** - Texto descritivo do atendimento (máximo 100 caracteres), campo editável.                        |

#### Botões:

- **Registrar:** grava as informações no sistema.
- **Home:** volta para a página inicial.

---

### Consulta

- Exibe uma tabela com os registros do dia atual por padrão.
- Permite filtrar registros por data.
- Cada registro possui um ícone de exclusão com confirmação dupla para evitar remoções acidentais.
- Possibilidade de imprimir os registros escolhendo um intervalo de até 31 dias.
- Possibilidade de salvar os registros em arquivo Excel, selecionando intervalo de até 31 dias e local de salvamento.

#### Botões:

- **Voltar:** retorna para a tela Home.
- **Imprimir:** habilita a seleção do intervalo (até 31 dias) e abre página para impressão.
- **Exportar:** habilita seleção do intervalo (até 31 dias) e abre opção para exportar em arquivo Excel.

---

## Como usar

1. Acesse a página **Home** para navegação principal.
2. Na página **Registro**, insira as informações do atendimento e pressione **Registrar** para salvar.
3. Na página **Consulta**, visualize e gerencie os registros, utilize filtros, função de exclusão, impressão ou exportação.

---

## Desenvolvedor

- Responsável: Pedro Jr
CRBB DF - SETOR GESTAO DE CONTRATOS, PLANE E INFOR
---


