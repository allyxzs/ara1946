# ara1946 · Amazon Ingredients Explorer

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Frutas amazónicas, peces de río y despensa de yuca, explorados por temporada.**

## Qué hace

Explora doce ingredientes amazónicos (açaí, cupuaçu, tucumã, pupunha, nuez de Brasil, pirarucu, tambaqui, jambu, tucupi, harina de yuca y más) por categoría y mes, poniendo primero lo de temporada, con notas de sabor, maridajes y días de conservación.

## Demo (determinística, sin conexión)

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

Gráfico generado por la propia herramienta (`./bin/ara1946 grafico assets/grafico.svg`):

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

```bash
./bin/ara1946 serve        # http://127.0.0.1:19460
./bin/ara1946 --version
make check
```

Luego abre la dirección impresa (solo 127.0.0.1). La interfaz es trilingüe: inglés por defecto, con selector PT/ES y preferencia guardada.

## API local

| Endpoint | Description |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara1946","porta":19460}` — revisión de salud |
| `GET /api/demo` | resultado demo determinístico |
| `POST /api/explore` | cálculo principal, cuerpo JSON como `exemplo/explore.json` |

## Pruebas

```bash
make check
```

Las pruebas cubren cálculos del núcleo, validación, determinismo del gráfico, la página trilingüe (mismas claves i18n en EN/PT/ES, selector, localStorage) y los tres README.

## Privacidad

Todo corre localmente en 127.0.0.1 con cero dependencias: sin llamadas de red, sin telemetría, sin cuenta. Tus entradas nunca salen de tu máquina.

## Límites honestos

Un explorador de orientación, no una guía de compra o seguridad. Peces e ingredientes silvestres requieren revisión local, legal y de seguridad alimentaria; algunas especies están protegidas o en veda.

## Licencia

MIT © 2026 allyxzs. Parte de la familia ARA (19xx · Comida, Sabor y Orígenes).
