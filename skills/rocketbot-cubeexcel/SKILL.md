---
name: rocketbot-cubeexcel
description: 'Module for advanced Excel pivot table (Cube) automation: refresh, add/remove fields, add/apply/clear
  filters, list items, open fields and list subfields. Use ao automatizar com o módulo CubeExcel no Rocketbot Studio
  via MCP.'
metadata:
  origem: consolidada
---

# Skill — CubeExcel

> **Versão:** 2.4.4  
> **Autor:** Rocketbot  
> **Repositório:** https://github.com/rocketbot-cl/CubeExcel  
> **Market:** https://market.rocketbot.com/module/CubeExcel

## Descrição
Module for advanced Excel pivot table (Cube) automation: refresh, add/remove fields, add/apply/clear filters, list items, open fields and list subfields.

## Comandos Disponíveis

### `updatePivot`
**Nome:** Refresh Pivot table  
**Descrição:** Refresh a pivot table  
**Parâmetros:**
- `sheet`: Sheet [input] [required]
- `table`: Pivote table name [input] [required]

### `pivotTable`
**Nome:** Add Field - Cube  
**Descrição:** Add field to a pivot table  
**Parâmetros:**
- `sheet`: Sheet [input] [required]
- `table`: Pivote table name [input] [required]
- `option_`: Select option (Add Row/Add Column/Add Data) [select] [required]
- `data`: Field to add [input] [required]

### `removeField`
**Nome:** Remove Field - Cube  
**Descrição:** Remove field from a pivot table  
**Parâmetros:**
- `sheet`: Sheet [input] [required]
- `table`: Pivote table name [input] [required]
- `data`: Field to add [input] [required]

### `filter`
**Nome:** Add Filter - Cube  
**Descrição:** Filter a pivot table  
**Parâmetros:**
- `sheet`: Sheet [input] [required]
- `table`: Pivote table name [input] [required]
- `data`: Filter [input] [required]
- `more`: Opened Filter [input] [optional]

### `applyFilter`
**Nome:** Apply Filter - Cube  
**Descrição:** Filter a pivot table  
**Parâmetros:**
- `sheet`: Sheet [input] [required]
- `table`: Pivote table name [input] [required]
- `data`: Filter [input] [required]
- `filter`: Opened Filter [input] [required]
- `numAsText`: Number as text [checkbox] [optional]

### `clearFilter`
**Nome:** Clear Filter - Cube  
**Descrição:** Clear a filter from a pivot table  
**Parâmetros:**
- `sheet`: Sheet [input] [required]
- `table`: Pivote table name [input] [required]
- `data`: Filter [input] [required]

### `clearAllFilters`
**Nome:** Clear All Filters - Cube  
**Descrição:** Clear all filters from a pivot table  
**Parâmetros:**
- `sheet`: Sheet [input] [required]
- `table`: Pivote table name [input] [required]

### `getVisibleItems`
**Nome:** List Visible Items - Cube  
**Descrição:** List visible items of a field from a Pivot Table - Cube  
**Parâmetros:**
- `sheet`: Sheet [input] [required]
- `table`: Pivote table name [input] [required]
- `data`: Field [input] [required]
- `result`: Assign result to variable [input] [optional]

### `open`
**Nome:** Open Field  
**Descrição:** Open a field. Similar to click on plus button  
**Parâmetros:**
- `sheet`: Sheet [input] [required]
- `table`: Pivote table name [input] [required]
- `data`: Field [input] [required]
- `child`: Cell field [input] [optional]

### `listFields`
**Nome:** List Fields  
**Descrição:** List all available table fields  
**Parâmetros:**
- `sheet`: Sheet [input] [required]
- `table`: Pivote table name [input] [required]
- `result`: Assign result to variable [input] [optional]

### `listSubField`
**Nome:** List SubField  
**Descrição:** List Pivot Table from a Cube Field  
**Parâmetros:**
- `sheet`: Sheet [input] [required]
- `table`: Pivote table name [input] [required]
- `data`: Field [input] [required]
- `result`: Assign result to variable [input] [optional]

## Aprendizados e Melhorias
> Esta secao e atualizada automaticamente pelo assistente a cada execucao.

### Padroes Observados
_(vazio)_

### Erros Comuns e Solucoes
_(vazio)_

### Melhores Praticas
_(vazio)_

### Historico de Versoes da Skill
_(vazio)_
