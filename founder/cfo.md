# Unit economics: App de reservas y pagos para gimnasios (implementación por gimnasio, reutilizando la base de Blood & Sand)

Every number below comes from the input file. Nothing is looked up or guessed.

## One implementación (gimnasio)

| line | per implementación (gimnasio) |
| --- | ---: |
| Price | $1,800,000.00 |
| Adaptación y marca: 40 h x $15.000 (costo de oportunidad propio, estimado) | -$600,000.00 |
| Puesta en marcha: dominio, VPS primer mes, certificación Webpay asistida (estimado) | -$60,000.00 |
| Migración de alumnos y capacitación: 8 h x $15.000 (estimado) | -$120,000.00 |
| **Contribution** (what each implementación (gimnasio) leaves to pay the fixed costs) | **$1,020,000.00** (57%) |

## The margin that matters

Fixed costs: $155,000 a month (Herramientas de desarrollo con IA (estimado ~USD 100) $95,000, Servidor demo + repositorio + correo (estimado) $20,000, Contador / boletas (estimado) $40,000).

- **Break-even: 1 implementación (gimnasio)s a day.** Below that you lose money every month.
- **Profit margin at your plan** (1 a day): **48%** of every sale, after every cost.

## Year 1, month by month

| month | implementación (gimnasio)s a day | revenue | profit | cumulative (after $375,000 startup) |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | $1,800,000 | $865,000 | $490,000 |
| 2 | 0 | $0 | -$155,000 | $335,000 |
| 3 | 0 | $0 | -$155,000 | $180,000 |
| 4 | 1 | $1,800,000 | $865,000 | $1,045,000 |
| 5 | 0 | $0 | -$155,000 | $890,000 |
| 6 | 1 | $1,800,000 | $865,000 | $1,755,000 |
| 7 | 0 | $0 | -$155,000 | $1,600,000 |
| 8 | 1 | $1,800,000 | $865,000 | $2,465,000 |
| 9 | 0 | $0 | -$155,000 | $2,310,000 |
| 10 | 1 | $1,800,000 | $865,000 | $3,175,000 |
| 11 | 1 | $1,800,000 | $865,000 | $4,040,000 |
| 12 | 1 | $1,800,000 | $865,000 | $4,905,000 |

- **Year 1 operating profit: $5,280,000** on $12,600,000 of revenue.
- After the $375,000 startup spend: $4,905,000.
- Startup money earned back: month 1.
- Cash you need before it pays for itself: **$375,000**.

## What if

| scenario | margin at plan | break-even a day | year 1 profit |
| --- | ---: | ---: | ---: |
| Base plan | 48% | 1 | $5,280,000 |
| Price -10% | 42% | 1 | $4,020,000 |
| Volume -20% | 46% | 1 | $3,852,000 |
| Unit costs +15% | 42% | 1 | $4,461,000 |

No red flags in these numbers. They are only as good as the inputs: check every cost against a real quote.
