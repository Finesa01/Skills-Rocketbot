---
name: rocketbot-pivottableexcel
description: 'Excel Pivot Tables: create, refresh, add/remove fields, filter, manage timelines, change data source,
  expand items, list pivot tables. Use ao automatizar com o módulo PivotTableExcel no Rocketbot Studio via MCP.'
metadata:
  origem: consolidada
---

# Skill - PivotTableExcel

> **Versao:** 2.7.13
> **Autor:** Danilo Toro
> **Repositorio:** https://github.com/rocketbot-cl/PivotTableExcel
> **Market:** https://market.rocketbot.com/module/PivotTableExcel

## Descricao
Excel Pivot Tables: create, refresh, add/remove fields, filter, manage timelines, change data source, expand items, list pivot tables.

## Comandos Disponiveis

### `createPivotTable`
**Nome:** Create
**Descricao:** Create a new pivot table
**Parametros:**
- `data`: Data range (input, required)
- `destination`: Destination Cell (input, required)
- `tableName`: Pivot table name (input, required)

### `refreshPivot`
**Nome:** Refresh
**Descricao:** Refresh a pivot table
**Parametros:**
- `sheet`: Sheet (input, required)
- `all`: Refresh all (checkbox, optional)
- `table`: Pivot table name (input, optional)

### `addField`
**Nome:** Add field
**Descricao:** Add field to a pivot table
**Parametros:**
- `sheet`: Sheet (input, required)
- `table`: Pivot table name (input, required)
- `data`: Field to add (input, required)
- `option_`: Select option (select, required)
- `data_field_func`: Select a function (select, optional)
- `data_field_name`: Field name (input, optional)

### `addCalculatedField`
**Nome:** Add calculated field
**Descricao:** Create a calculated field in a pivot table
**Parametros:**
- `sheet`: Sheet (input, required)
- `table`: Pivot table name (input, required)
- `name`: Calculated field name (input, required)
- `formula`: Formula (input, required)
- `add_to_values`: Add to values (checkbox, optional)
- `data_field_func`: Aggregation function (select, optional)
- `data_field_name`: Values display name (input, optional)

### `removeField`
**Nome:** Remove field
**Descricao:** Remove a field from a pivot table
**Parametros:**
- `sheet`: Sheet (input, required)
- `table`: Pivot table name (input, required)
- `data`: Field to remove (input, required)

### `filter`
**Nome:** Filter
**Descricao:** Filter a pivot table
**Parametros:**
- `sheet`: Sheet (input, required)
- `table`: Pivot table name (input, required)
- `filter`: Filter name (input, required)
- `clean`: Clear All Filters (checkbox, optional)
- `value`: Filter(s) name to check (input, optional)
- `noCheck`: Filter(s) name to uncheck (input, optional)

### `filter_value`
**Nome:** Filter Values
**Descricao:** Filter a pivot table values
**Parametros:**
- `sheet`: Sheet (input, required)
- `table`: Pivot table name (input, required)
- `filter`: Base field name (input, required)
- `field`: Field to apply the filter to (input, required)
- `clean`: Clear All Filters (checkbox, optional)
- `filter_type`: Select filter (select, required)
- `value`: Filter(s) name to check (input, optional)

### `listFields`
**Nome:** List Fields
**Descricao:** List all available table fields
**Parametros:**
- `sheet`: Sheet (input, required)
- `table`: Pivot table name (input, required)
- `result`: Assign result to variable (input, required)

### `changeOrigin`
**Nome:** Change pivot table data
**Descricao:** Change the source data range of a pivot table
**Parametros:**
- `sheet`: Sheet (input, required)
- `table`: Pivot table name (input, required)
- `range`: New Range (input, required)

### `getItems`
**Nome:** List Filter Items
**Descricao:** Return all items from filter
**Parametros:**
- `sheet`: Sheet (input, required)
- `table`: Pivot table name (input, required)
- `filter`: Filter name (input, required)
- `result`: Assign result to variable (input, required)

### `create_slider`
**Nome:** Insert timeline
**Descricao:** Create a new timeline.
**Parametros:**
- `sheet`: Sheet (input, required)
- `table`: Pivot table name (input, required)
- `field`: Pivot table field (input, required)
- `range`: Position range (input, required)

### `filter_slider`
**Nome:** Filter slider
**Descricao:** Sets the timeline's filter.
**Parametros:**
- `sheet`: Sheet (input, required)
- `name`: Slider name (input, required)
- `start`: Start date (input, required)
- `end`: End date (input, required)

### `visible`
**Nome:** Filter status
**Descricao:** Checks whether the element is marked in the field filter as visible or not visible.
**Parametros:**
- `sheet`: Sheet (input, required)
- `table`: Pivot table name (input, required)
- `filter`: Field name (input, required)
- `value`: Filter element to check (input, required)
- `result`: Assign result to variable (input, required)

### `pivot_table_tabular`
**Nome:** Change table format to tabular
**Descricao:** Changes the field of the pivot table to tabular format.
**Parametros:**
- `sheet`: Sheet (input, required)
- `table`: Table name (input, required)
- `fields`: Pivot fields (input, required)

### `pivot_table_delete_subtotal`
**Nome:** Delete subtotals
**Descricao:** Erase the subtotals from the pivot table.
**Parametros:**
- `sheet`: Sheet (input, required)
- `table`: Table name (input, required)
- `fields`: Pivot fields (input, required)

### `pivot_table_repet_labels`
**Nome:** Repeat label
**Descricao:** Allows to the pivot table to repeat labels.
**Parametros:**
- `sheet`: Sheet (input, required)
- `table`: Table name (input, required)
- `fields`: Pivot fields (input, required)

### `ungroup`
**Nome:** Expand items
**Descricao:** Expand all items in the field that is collapsed
**Parametros:**
- `sheet`: Sheet (input, required)
- `table`: Pivot table name (input, required)
- `field`: Field (input, required)
- `item`: Item to expand (input, required)

### `listPivots`
**Nome:** List pivot tables in sheet
**Descricao:** Returns a list with all pivot tables in the sheet
**Parametros:**
- `sheet`: Sheet (input, required)
- `result`: Assign result to variable (input, required)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
