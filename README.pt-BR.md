# ara1946 · Amazon Ingredients Explorer

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Frutas amazônicas, peixes de rio e despensa de mandioca, explorados por estação.**

## O que faz

Explora doze ingredientes amazônicos (açaí, cupuaçu, tucumã, pupunha, castanha-do-pará, pirarucu, tambaqui, jambu, tucupi, farinha de mandioca e mais) por categoria e mês, colocando o que está na estação primeiro, com notas de sabor, combinações e dias de conservação.

## Demo (determinística, offline)

```bash
./bin/ara1946 demo
./bin/ara1946 explore exemplo/explore.json
```

```json
{
  "category": "fruit",
  "month": 3,
  "in_season_count": 5,
  "peak_month": 1,
  "finds": [
    {
      "name": "castanha_do_para",
      "category": "fruit",
      "in_season": true,
      "flavor": "rich, milky, crunchy",
      "pairs": "farofa, pesto, sweets",
      "storage_days": 180,
      "score": 13.0
    },
    {
      "name": "pupunha",
      "category": "fruit",
      "in_season": true,
      "flavor": "starchy, chestnut-like when boiled",
      "pairs": "coffee, honey",
      "storage_days": 5,
      "score": 10.5
    },
    {
      "name": "cupuacu",
      "category": "fruit",
      "in_season": true,
      "flavor": "tangy, chocolate-pear aroma",
      "pairs": "cream, chocolate",
      "storage_days": 4,
      "score": 10.4
    },
    {
      "name": "tucuma",
      "category": "fruit",
      "in_season": true,
      "flavor": "oily, carrot-like, dense",
      "pairs": "x-caboquinho sandwich, coffee",
      "storage_days": 3,
      "score": 10.3
    },
    {
      "name": "acai",
      "category": "fruit",
      "in_season": true,
      "flavor": "earthy, fatty, low sugar",
      "pairs": "tapioca flour, fried fish",
      "storage_days": 1,
      "score": 10.1
    }
  ],
  "warnings": [
    "perishable"
  ]
}
```

![Screenshot](assets/print.png)

Gráfico gerado pela própria ferramenta (`./bin/ara1946 grafico assets/grafico.svg`):

![grafico](assets/grafico.svg)

## Como rodar

```bash
./bin/ara1946 serve        # http://127.0.0.1:19460
./bin/ara1946 --version
make check
```

Depois abra o endereço impresso (só 127.0.0.1). A interface é trilíngue: inglês padrão, com seletor PT/ES e preferência salva.

## API local

| Endpoint | Description |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara1946","porta":19460}` — checagem de saúde |
| `GET /api/demo` | resultado demo determinístico |
| `POST /api/explore` | cálculo principal, corpo JSON como `exemplo/explore.json` |

## Testes

```bash
make check
```

Os testes cobrem cálculos do núcleo, validação, determinismo do gráfico, a página trilíngue (mesmas chaves i18n em EN/PT/ES, seletor, localStorage) e os três READMEs.

## Privacidade

Tudo roda localmente em 127.0.0.1 com zero dependências: sem chamadas de rede, sem telemetria, sem conta. Suas entradas nunca saem da sua máquina.

## Limites honestos

Um explorador de orientação, não um guia de compra ou segurança. Peixes e ingredientes silvestres pedem checagem local, legal e de segurança alimentar; algumas espécies são protegidas ou têm defeso.

## Licença

MIT © 2026 allyxzs. Parte da família ARA (19xx · Comida, Sabor & Origens).
