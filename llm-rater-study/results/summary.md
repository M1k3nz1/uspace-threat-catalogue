# LLM-rater study: computed results
Models: LLM A (Claude Sonnet 5.5), LLM B (Claude Haiku 5.5), LLM C (Claude Opus 4.6), LLM D (Claude Opus 5), LLM E (Claude Opus 5.5), LLM F (OpenAI GPT-6), LLM G (Google Gemini 3.5 Flash-Lite)
Published mean DREAD-S: 3.55

## LLM A (Claude Sonnet 5.5) (K=3 runs)
| Dim | alpha | ICC(2,1) | MAD vs published | within +-1 (DREAD-S: same band) |
|---|---|---|---|---|
| D | 0.94 | 0.94 | 0.96 | 0.80 |
| R | 0.77 | 0.77 | 1.04 | 0.76 |
| E | 0.72 | 0.72 | 1.79 | 0.40 |
| A | 0.89 | 0.89 | 1.52 | 0.58 |
| D2 | 0.86 | 0.86 | 1.65 | 0.49 |
| S | 0.94 | 0.95 | 0.65 | 0.93 |
| DREAD-S | 0.90 | 0.90 | 0.50 | 0.38 |

Run-to-run MAD (5 DREAD ratings): 0.57; MAD vs published: five ratings 1.39, S 0.65; signed mean (LLM - published) D,R,E,A,D2,S = [-0.9, -0.41, -1.58, -1.29, -1.29, -0.54]; mean DREAD-S 3.05

| Rater | tau | bands changed | bands raised | top-10 overlap | first | anchor rank | gov in 12 lowest | highest band |
|---|---|---|---|---|---|---|---|---|
| run 1 | 0.64 | 32 | 0 | 0.60 | INF-01-D | 4 | 0.83 | High |
| run 2 | 0.59 | 32 | 0 | 0.60 | INF-01-D | 5 | 0.83 | High |
| run 3 | 0.64 | 32 | 0 | 0.70 | INF-01-D | 4 | 0.67 | High |
| median of runs | 0.65 | 32 | 0 | 0.70 | INF-01-D | 2 | 0.83 | High |

## LLM B (Claude Haiku 5.5) (K=3 runs)
| Dim | alpha | ICC(2,1) | MAD vs published | within +-1 (DREAD-S: same band) |
|---|---|---|---|---|
| D | 0.90 | 0.90 | 1.12 | 0.74 |
| R | 0.80 | 0.81 | 1.08 | 0.70 |
| E | 0.77 | 0.77 | 1.44 | 0.58 |
| A | 0.80 | 0.80 | 1.31 | 0.63 |
| D2 | 0.75 | 0.76 | 1.76 | 0.44 |
| S | 0.91 | 0.91 | 0.67 | 0.91 |
| DREAD-S | 0.86 | 0.86 | 0.43 | 0.47 |

Run-to-run MAD (5 DREAD ratings): 0.70; MAD vs published: five ratings 1.34, S 0.67; signed mean (LLM - published) D,R,E,A,D2,S = [-0.96, 0.23, -0.87, -0.97, -1.37, -0.45]; mean DREAD-S 3.18

| Rater | tau | bands changed | bands raised | top-10 overlap | first | anchor rank | gov in 12 lowest | highest band |
|---|---|---|---|---|---|---|---|---|
| run 1 | 0.51 | 24 | 3 | 0.60 | SVC-04-D | 5 | 0.50 | Critical |
| run 2 | 0.56 | 29 | 2 | 0.70 | SVC-03-E | 3 | 0.83 | High |
| run 3 | 0.60 | 30 | 2 | 0.50 | INF-01-D | 2 | 1.00 | Critical |
| median of runs | 0.59 | 26 | 1 | 0.70 | SVC-03-E | 5 | 0.83 | High |

## LLM C (Claude Opus 4.6) (K=3 runs)
| Dim | alpha | ICC(2,1) | MAD vs published | within +-1 (DREAD-S: same band) |
|---|---|---|---|---|
| D | 0.89 | 0.89 | 0.62 | 0.94 |
| R | 0.63 | 0.64 | 0.87 | 0.83 |
| E | 0.81 | 0.81 | 1.47 | 0.54 |
| A | 0.88 | 0.88 | 1.22 | 0.66 |
| D2 | 0.76 | 0.76 | 1.33 | 0.58 |
| S | 0.91 | 0.91 | 0.56 | 0.96 |
| DREAD-S | 0.86 | 0.86 | 0.29 | 0.68 |

Run-to-run MAD (5 DREAD ratings): 0.56; MAD vs published: five ratings 1.10, S 0.56; signed mean (LLM - published) D,R,E,A,D2,S = [-0.1, 0.03, -0.96, -0.71, -0.81, 0.34]; mean DREAD-S 3.42

| Rater | tau | bands changed | bands raised | top-10 overlap | first | anchor rank | gov in 12 lowest | highest band |
|---|---|---|---|---|---|---|---|---|
| run 1 | 0.60 | 17 | 2 | 0.60 | INF-01-S | 5 | 0.50 | High |
| run 2 | 0.56 | 18 | 1 | 0.60 | INF-01-S | 7 | 0.67 | High |
| run 3 | 0.58 | 15 | 3 | 0.70 | DAT-01-T | 11 | 0.33 | High |
| median of runs | 0.58 | 15 | 2 | 0.70 | INF-01-S | 8 | 0.67 | High |

## LLM D (Claude Opus 5) (K=3 runs)
| Dim | alpha | ICC(2,1) | MAD vs published | within +-1 (DREAD-S: same band) |
|---|---|---|---|---|
| D | 0.92 | 0.92 | 0.91 | 0.78 |
| R | 0.86 | 0.86 | 1.03 | 0.72 |
| E | 0.84 | 0.84 | 1.76 | 0.44 |
| A | 0.90 | 0.90 | 1.53 | 0.58 |
| D2 | 0.90 | 0.90 | 2.04 | 0.39 |
| S | 0.93 | 0.93 | 0.53 | 0.97 |
| DREAD-S | 0.92 | 0.92 | 0.48 | 0.42 |

Run-to-run MAD (5 DREAD ratings): 0.46; MAD vs published: five ratings 1.45, S 0.53; signed mean (LLM - published) D,R,E,A,D2,S = [-0.81, -0.73, -1.71, -1.21, -1.87, 0.06]; mean DREAD-S 3.09

| Rater | tau | bands changed | bands raised | top-10 overlap | first | anchor rank | gov in 12 lowest | highest band |
|---|---|---|---|---|---|---|---|---|
| run 1 | 0.61 | 29 | 0 | 0.70 | INF-01-D | 4 | 0.67 | High |
| run 2 | 0.65 | 35 | 0 | 0.80 | INF-01-S | 3 | 0.83 | High |
| run 3 | 0.61 | 26 | 0 | 0.60 | INF-01-S | 4 | 0.67 | High |
| median of runs | 0.61 | 32 | 0 | 0.60 | SVC-03-E | 4 | 0.67 | High |

## LLM E (Claude Opus 5.5) (K=3 runs)
| Dim | alpha | ICC(2,1) | MAD vs published | within +-1 (DREAD-S: same band) |
|---|---|---|---|---|
| D | 0.95 | 0.95 | 0.89 | 0.80 |
| R | 0.81 | 0.82 | 1.22 | 0.65 |
| E | 0.82 | 0.82 | 1.41 | 0.62 |
| A | 0.92 | 0.93 | 1.66 | 0.53 |
| D2 | 0.88 | 0.89 | 1.70 | 0.48 |
| S | 0.94 | 0.94 | 0.62 | 0.98 |
| DREAD-S | 0.89 | 0.89 | 0.39 | 0.49 |

Run-to-run MAD (5 DREAD ratings): 0.57; MAD vs published: five ratings 1.38, S 0.62; signed mean (LLM - published) D,R,E,A,D2,S = [-0.72, -0.08, -0.95, -1.17, -1.04, -0.08]; mean DREAD-S 3.24

| Rater | tau | bands changed | bands raised | top-10 overlap | first | anchor rank | gov in 12 lowest | highest band |
|---|---|---|---|---|---|---|---|---|
| run 1 | 0.55 | 27 | 0 | 0.70 | INF-01-D | 5 | 1.00 | High |
| run 2 | 0.56 | 29 | 2 | 0.70 | INF-01-D | 8 | 0.83 | Critical |
| run 3 | 0.56 | 24 | 3 | 0.70 | INF-01-S | 5 | 0.67 | Critical |
| median of runs | 0.58 | 26 | 2 | 0.70 | INF-01-D | 7 | 0.83 | Critical |

## LLM F (OpenAI GPT-6) (K=3 runs)
| Dim | alpha | ICC(2,1) | MAD vs published | within +-1 (DREAD-S: same band) |
|---|---|---|---|---|
| D | 0.92 | 0.92 | 0.90 | 0.80 |
| R | 0.48 | 0.52 | 1.52 | 0.56 |
| E | 0.74 | 0.74 | 1.22 | 0.69 |
| A | 0.79 | 0.80 | 0.95 | 0.78 |
| D2 | 0.74 | 0.74 | 1.21 | 0.71 |
| S | 0.87 | 0.88 | 0.66 | 0.90 |
| DREAD-S | 0.66 | 0.68 | 0.34 | 0.61 |

Run-to-run MAD (5 DREAD ratings): 0.68; MAD vs published: five ratings 1.16, S 0.66; signed mean (LLM - published) D,R,E,A,D2,S = [0.35, 1.31, -0.26, 0.03, 0.47, 0.26]; mean DREAD-S 3.73

| Rater | tau | bands changed | bands raised | top-10 overlap | first | anchor rank | gov in 12 lowest | highest band |
|---|---|---|---|---|---|---|---|---|
| run 1 | 0.47 | 17 | 9 | 0.40 | SVC-04-D | 11 | 0.50 | Critical |
| run 2 | 0.53 | 18 | 7 | 0.60 | INF-01-D | 24 | 0.50 | Critical |
| run 3 | 0.45 | 26 | 22 | 0.60 | DAT-01-T | 4 | 0.33 | Critical |
| median of runs | 0.53 | 20 | 14 | 0.60 | DAT-01-T | 8 | 0.67 | Critical |

## LLM G (Google Gemini 3.5 Flash-Lite) (K=3 runs)
| Dim | alpha | ICC(2,1) | MAD vs published | within +-1 (DREAD-S: same band) |
|---|---|---|---|---|
| D | 0.89 | 0.89 | 0.71 | 0.88 |
| R | 0.79 | 0.79 | 0.92 | 0.76 |
| E | 0.67 | 0.67 | 0.90 | 0.78 |
| A | 0.80 | 0.81 | 2.10 | 0.44 |
| D2 | 0.70 | 0.71 | 1.35 | 0.62 |
| S | 0.87 | 0.87 | 0.62 | 0.93 |
| DREAD-S | 0.88 | 0.88 | 0.36 | 0.61 |

Run-to-run MAD (5 DREAD ratings): 0.76; MAD vs published: five ratings 1.19, S 0.62; signed mean (LLM - published) D,R,E,A,D2,S = [-0.09, -0.42, -0.47, -1.48, -0.9, -0.08]; mean DREAD-S 3.29

| Rater | tau | bands changed | bands raised | top-10 overlap | first | anchor rank | gov in 12 lowest | highest band |
|---|---|---|---|---|---|---|---|---|
| run 1 | 0.53 | 21 | 1 | 0.60 | SVC-04-D | 10 | 0.67 | High |
| run 2 | 0.51 | 19 | 1 | 0.60 | SVC-04-D | 10 | 0.83 | High |
| run 3 | 0.61 | 21 | 1 | 0.60 | SVC-04-D | 11 | 1.00 | High |
| median of runs | 0.58 | 18 | 0 | 0.80 | SVC-04-D | 9 | 0.83 | High |

## All 21 runs pooled
| Dim | alpha | ICC(2,1) | MAD vs published | within +-1 |
|---|---|---|---|---|
| D | 0.82 | 0.82 | 0.87 | 0.82 |
| R | 0.55 | 0.56 | 1.10 | 0.71 |
| E | 0.56 | 0.57 | 1.43 | 0.58 |
| A | 0.75 | 0.75 | 1.47 | 0.60 |
| D2 | 0.57 | 0.58 | 1.58 | 0.53 |
| S | 0.84 | 0.84 | 0.62 | 0.94 |
| DREAD-S | 0.66 | 0.67 | 0.40 | 0.52 |

| Rater | tau | bands changed | bands raised | top-10 overlap | first | anchor rank | gov in 12 lowest | highest band |
|---|---|---|---|---|---|---|---|---|
| median of all runs | 0.63 | 21 | 1 | 0.70 | INF-01-D | 5 | 0.83 | Critical |

## Claude runs only (15 runs pooled)
| Dim | alpha | ICC(2,1) | MAD vs published | within +-1 |
|---|---|---|---|---|
| D | 0.87 | 0.87 | 0.90 | 0.81 |
| R | 0.68 | 0.69 | 1.05 | 0.73 |
| E | 0.68 | 0.68 | 1.57 | 0.51 |
| A | 0.83 | 0.83 | 1.45 | 0.59 |
| D2 | 0.75 | 0.76 | 1.70 | 0.48 |
| S | 0.85 | 0.85 | 0.61 | 0.95 |
| DREAD-S | 0.79 | 0.79 | 0.42 | 0.49 |

| Rater | tau | bands changed | bands raised | top-10 overlap | first | anchor rank | gov in 12 lowest | highest band |
|---|---|---|---|---|---|---|---|---|
| median of Claude runs | 0.65 | 25 | 1 | 0.80 | INF-01-D | 6 | 0.67 | Critical |

## Between-model agreement (means of each model's runs)

LLM A (Claude Sonnet 5.5) vs LLM B (Claude Haiku 5.5)
| Dim | Pearson r | MAD of run means |
|---|---|---|
| D | 0.93 | 0.56 |
| R | 0.90 | 0.77 |
| E | 0.90 | 0.78 |
| A | 0.90 | 0.61 |
| D2 | 0.85 | 0.62 |
| S | 0.96 | 0.28 |
| DREAD-S tau | 0.81 | 0.15 |

LLM A (Claude Sonnet 5.5) vs LLM C (Claude Opus 4.6)
| Dim | Pearson r | MAD of run means |
|---|---|---|
| D | 0.93 | 0.90 |
| R | 0.77 | 0.72 |
| E | 0.80 | 0.81 |
| A | 0.94 | 0.69 |
| D2 | 0.92 | 0.63 |
| S | 0.93 | 0.88 |
| DREAD-S tau | 0.76 | 0.37 |

LLM A (Claude Sonnet 5.5) vs LLM D (Claude Opus 5)
| Dim | Pearson r | MAD of run means |
|---|---|---|
| D | 0.96 | 0.32 |
| R | 0.94 | 0.40 |
| E | 0.93 | 0.35 |
| A | 0.94 | 0.45 |
| D2 | 0.91 | 0.64 |
| S | 0.96 | 0.60 |
| DREAD-S tau | 0.86 | 0.11 |

LLM A (Claude Sonnet 5.5) vs LLM E (Claude Opus 5.5)
| Dim | Pearson r | MAD of run means |
|---|---|---|
| D | 0.95 | 0.46 |
| R | 0.94 | 0.61 |
| E | 0.91 | 0.71 |
| A | 0.93 | 0.64 |
| D2 | 0.93 | 0.54 |
| S | 0.95 | 0.47 |
| DREAD-S tau | 0.79 | 0.22 |

LLM A (Claude Sonnet 5.5) vs LLM F (OpenAI GPT-6)
| Dim | Pearson r | MAD of run means |
|---|---|---|
| D | 0.90 | 1.31 |
| R | 0.66 | 1.79 |
| E | 0.73 | 1.45 |
| A | 0.87 | 1.38 |
| D2 | 0.63 | 1.92 |
| S | 0.96 | 0.80 |
| DREAD-S tau | 0.73 | 0.68 |

LLM A (Claude Sonnet 5.5) vs LLM G (Google Gemini 3.5 Flash-Lite)
| Dim | Pearson r | MAD of run means |
|---|---|---|
| D | 0.90 | 0.91 |
| R | 0.87 | 0.56 |
| E | 0.67 | 1.28 |
| A | 0.91 | 0.78 |
| D2 | 0.79 | 0.85 |
| S | 0.92 | 0.53 |
| DREAD-S tau | 0.79 | 0.25 |

LLM B (Claude Haiku 5.5) vs LLM C (Claude Opus 4.6)
| Dim | Pearson r | MAD of run means |
|---|---|---|
| D | 0.93 | 0.89 |
| R | 0.79 | 0.67 |
| E | 0.77 | 0.76 |
| A | 0.87 | 0.63 |
| D2 | 0.85 | 0.76 |
| S | 0.94 | 0.79 |
| DREAD-S tau | 0.73 | 0.27 |

LLM B (Claude Haiku 5.5) vs LLM D (Claude Opus 5)
| Dim | Pearson r | MAD of run means |
|---|---|---|
| D | 0.93 | 0.53 |
| R | 0.87 | 1.01 |
| E | 0.91 | 0.87 |
| A | 0.94 | 0.52 |
| D2 | 0.88 | 0.67 |
| S | 0.95 | 0.52 |
| DREAD-S tau | 0.82 | 0.14 |

LLM B (Claude Haiku 5.5) vs LLM E (Claude Opus 5.5)
| Dim | Pearson r | MAD of run means |
|---|---|---|
| D | 0.94 | 0.54 |
| R | 0.86 | 0.71 |
| E | 0.83 | 0.66 |
| A | 0.88 | 0.75 |
| D2 | 0.89 | 0.64 |
| S | 0.93 | 0.46 |
| DREAD-S tau | 0.77 | 0.17 |

LLM B (Claude Haiku 5.5) vs LLM F (OpenAI GPT-6)
| Dim | Pearson r | MAD of run means |
|---|---|---|
| D | 0.95 | 1.31 |
| R | 0.72 | 1.22 |
| E | 0.72 | 0.95 |
| A | 0.90 | 1.09 |
| D2 | 0.54 | 1.96 |
| S | 0.94 | 0.72 |
| DREAD-S tau | 0.71 | 0.55 |

LLM B (Claude Haiku 5.5) vs LLM G (Google Gemini 3.5 Flash-Lite)
| Dim | Pearson r | MAD of run means |
|---|---|---|
| D | 0.93 | 0.88 |
| R | 0.83 | 0.78 |
| E | 0.60 | 0.96 |
| A | 0.83 | 1.04 |
| D2 | 0.83 | 0.72 |
| S | 0.92 | 0.49 |
| DREAD-S tau | 0.75 | 0.20 |

LLM C (Claude Opus 4.6) vs LLM D (Claude Opus 5)
| Dim | Pearson r | MAD of run means |
|---|---|---|
| D | 0.96 | 0.74 |
| R | 0.79 | 0.94 |
| E | 0.70 | 0.85 |
| A | 0.92 | 0.74 |
| D2 | 0.91 | 1.10 |
| S | 0.96 | 0.36 |
| DREAD-S tau | 0.80 | 0.35 |

LLM C (Claude Opus 4.6) vs LLM E (Claude Opus 5.5)
| Dim | Pearson r | MAD of run means |
|---|---|---|
| D | 0.96 | 0.68 |
| R | 0.72 | 0.98 |
| E | 0.76 | 0.73 |
| A | 0.91 | 0.78 |
| D2 | 0.94 | 0.64 |
| S | 0.93 | 0.46 |
| DREAD-S tau | 0.72 | 0.23 |

LLM C (Claude Opus 4.6) vs LLM F (OpenAI GPT-6)
| Dim | Pearson r | MAD of run means |
|---|---|---|
| D | 0.95 | 0.62 |
| R | 0.83 | 1.29 |
| E | 0.86 | 0.78 |
| A | 0.88 | 0.85 |
| D2 | 0.59 | 1.46 |
| S | 0.94 | 0.38 |
| DREAD-S tau | 0.73 | 0.32 |

LLM C (Claude Opus 4.6) vs LLM G (Google Gemini 3.5 Flash-Lite)
| Dim | Pearson r | MAD of run means |
|---|---|---|
| D | 0.94 | 0.39 |
| R | 0.72 | 0.69 |
| E | 0.35 | 1.08 |
| A | 0.93 | 1.03 |
| D2 | 0.82 | 0.62 |
| S | 0.94 | 0.53 |
| DREAD-S tau | 0.73 | 0.18 |

LLM D (Claude Opus 5) vs LLM E (Claude Opus 5.5)
| Dim | Pearson r | MAD of run means |
|---|---|---|
| D | 0.96 | 0.42 |
| R | 0.93 | 0.78 |
| E | 0.87 | 0.81 |
| A | 0.95 | 0.53 |
| D2 | 0.92 | 0.85 |
| S | 0.95 | 0.33 |
| DREAD-S tau | 0.77 | 0.21 |

LLM D (Claude Opus 5) vs LLM F (OpenAI GPT-6)
| Dim | Pearson r | MAD of run means |
|---|---|---|
| D | 0.93 | 1.17 |
| R | 0.64 | 2.07 |
| E | 0.64 | 1.54 |
| A | 0.91 | 1.24 |
| D2 | 0.50 | 2.45 |
| S | 0.97 | 0.28 |
| DREAD-S tau | 0.74 | 0.65 |

LLM D (Claude Opus 5) vs LLM G (Google Gemini 3.5 Flash-Lite)
| Dim | Pearson r | MAD of run means |
|---|---|---|
| D | 0.93 | 0.74 |
| R | 0.89 | 0.62 |
| E | 0.73 | 1.30 |
| A | 0.89 | 0.86 |
| D2 | 0.82 | 1.12 |
| S | 0.95 | 0.36 |
| DREAD-S tau | 0.79 | 0.25 |

LLM E (Claude Opus 5.5) vs LLM F (OpenAI GPT-6)
| Dim | Pearson r | MAD of run means |
|---|---|---|
| D | 0.94 | 1.11 |
| R | 0.58 | 1.65 |
| E | 0.70 | 1.06 |
| A | 0.85 | 1.34 |
| D2 | 0.51 | 1.85 |
| S | 0.95 | 0.46 |
| DREAD-S tau | 0.65 | 0.51 |

LLM E (Claude Opus 5.5) vs LLM G (Google Gemini 3.5 Flash-Lite)
| Dim | Pearson r | MAD of run means |
|---|---|---|
| D | 0.93 | 0.72 |
| R | 0.89 | 0.68 |
| E | 0.65 | 0.96 |
| A | 0.89 | 0.83 |
| D2 | 0.80 | 0.79 |
| S | 0.92 | 0.40 |
| DREAD-S tau | 0.72 | 0.21 |

LLM F (OpenAI GPT-6) vs LLM G (Google Gemini 3.5 Flash-Lite)
| Dim | Pearson r | MAD of run means |
|---|---|---|
| D | 0.96 | 0.60 |
| R | 0.67 | 1.73 |
| E | 0.42 | 0.83 |
| A | 0.83 | 1.63 |
| D2 | 0.69 | 1.45 |
| S | 0.96 | 0.41 |
| DREAD-S tau | 0.75 | 0.45 |

## Between-model agreement by provider group (MAD of the five DREAD ratings, run means; Kendall tau of DREAD-S)

Claude vs Claude: 10 pairs; MAD 0.43-0.87 (mean 0.69); tau 0.72-0.86 (mean 0.78)
Claude vs other provider: 10 pairs; MAD 0.76-1.69 (mean 1.12); tau 0.65-0.79 (mean 0.73)
