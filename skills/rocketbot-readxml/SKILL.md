---
name: rocketbot-readxml
description: Referência de comandos do módulo Rocketbot readXML. Use quando o bot precisar extrair dados de faturas
  eletrônicas XML (Brasil tipo 33, Colômbia, Equador) ou converter arquivos XML e strings XML em dicionários Python.
  Inclui todos os parâmetros e estrutura JSON de cada comando.
---

# Módulo: readXML

**Versão:** 3.3 | **Plataformas:** Windows, Mac, Linux, Docker

Obtém as tags da fatura em XML. Suporta faturas eletrônicas de múltiplos países e conversão genérica de XML para dicionário.

## Estrutura de Comando (padrão módulo)

Todo comando de módulo segue esta estrutura no JSON do Rocketbot:
```json
{
  "father": "module",
  "command": "{\"module_name\":\"readXML\",\"module\":\"<fn>\",\"<param_id>\":\"<value>\"}",
  "module": "<fn>",
  "group": "scripts"
}
```

## Comandos Disponíveis

### Factura Electronica (33) - Brasil

**Função:** `getDataXML`

**Descrição:** Obtém os dados da fatura eletrônica tipo 33 (padrão brasileiro NF-e).

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho do XML | `path` | file_select | Sim | Caminho do arquivo XML da NF-e |
| Variável resultado | `result` | input | Sim | Variável onde salvar os dados extraídos |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"readXML\",\"module\":\"getDataXML\",\"path\":\"C:/NFe/nota_fiscal.xml\",\"result\":\"dados_nfe\"}",
  "module": "getDataXML",
  "group": "scripts"
}
```

---

### Factura Electronica (Colombia)

**Função:** `ColFactura`

**Descrição:** Obtém os dados de fatura eletrônica colombiana.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho do XML | `path` | file_select | Sim | Caminho do arquivo XML da fatura colombiana |
| Variável resultado | `result` | input | Sim | Variável onde salvar os dados |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"readXML\",\"module\":\"ColFactura\",\"path\":\"C:/Facturas/factura_col.xml\",\"result\":\"dados_fatura_col\"}",
  "module": "ColFactura",
  "group": "scripts"
}
```

---

### Factura Electronica (Ecuador)

**Função:** `EcuFactura`

**Descrição:** Obtém os dados de fatura eletrônica equatoriana.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho do XML | `path` | file_select | Sim | Caminho do arquivo XML da fatura equatoriana |
| Variável resultado | `result` | input | Sim | Variável onde salvar os dados |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"readXML\",\"module\":\"EcuFactura\",\"path\":\"C:/Facturas/factura_ecu.xml\",\"result\":\"dados_fatura_ecu\"}",
  "module": "EcuFactura",
  "group": "scripts"
}
```

---

### Arquivo XML a Dicionário

**Função:** `xml2Dict`

**Descrição:** Converte um arquivo XML em dicionário Python.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho do XML | `path` | file_select | Sim | Caminho do arquivo XML |
| Codificação | `encoding` | input | Não | Codificação do arquivo (ex: latin-1, utf-8) |
| Variável resultado | `result` | input | Sim | Variável onde salvar o dicionário |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"readXML\",\"module\":\"xml2Dict\",\"path\":\"C:/dados.xml\",\"encoding\":\"utf-8\",\"result\":\"xml_dict\"}",
  "module": "xml2Dict",
  "group": "scripts"
}
```

---

### XML a Dicionário

**Função:** `xml_str2Dict`

**Descrição:** Converte uma string XML (variável) em dicionário Python.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| XML | `xml` | input | Sim | String XML (variável ou texto literal) |
| Variável resultado | `result` | input | Sim | Variável onde salvar o dicionário |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"readXML\",\"module\":\"xml_str2Dict\",\"xml\":\"{xml_string}\",\"result\":\"xml_dict\"}",
  "module": "xml_str2Dict",
  "group": "scripts"
}
```

## 📦 Metadados do Módulo (Marketplace)
- **Versão:** 3.3
- **Autor:** Marcela Vergara
- **Repositório:** https://github.com/rocketbot-cl/readXML
- **Market:** https://market.rocketbot.com/module/readXML


## 🧠 Aprendizados e Melhorias
> Seção atualizada continuamente pelo assistente conforme o módulo é usado em automações reais.

### Padrões Observados
_(vazio — preencher com o uso)_

### Erros Comuns e Soluções
_(vazio — preencher com o uso)_

### Melhores Práticas
_(vazio — preencher com o uso)_

### Histórico de Versões da Skill
_(vazio — preencher com o uso)_
