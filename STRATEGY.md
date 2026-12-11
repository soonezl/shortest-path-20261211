# Shortest Path Blitz: Fastest Solver Wins

## Metode

Dijkstra (binary heap, `heapq`) sekali per **source yang berbeda** — query
dikelompokkan berdasarkan source. Setiap run berhenti begitu semua target
berbeda dari source itu sudah **settled** (keluar dari heap, saat itulah
jaraknya final). Jarak disimpan di array berversi (`dist` + `stamp`):
source baru tidak pernah membayar alokasi `[INF]*N` baru — jebakan lambat
yang disebut eksplisit di rules. Target dicek lewat array stamp juga
(bukan set), jadi tidak ada hashing per pop.

## Kenapa cepat

- Satu Dijkstra per source, bukan per query: 50.000 query atas 25 pasang
  (6 source) hanya butuh 6 kali Dijkstra.
- Early stop: pencarian berhenti di target terjauh, tidak menjelajah
  seluruh reach kalau target sudah ketemu semua.
- Parsing cepat: `map(int, data.split())` sekali untuk seluruh input.
- Integer eksak (Python int) — tanpa float, jadi jawaban di atas 2^53
  tetap tepat (rantai 10^12 x 20 = 2x10^13 teruji).
- Bobot 0, self-loop, parallel edge, s == t (jawab 0), dan unreachable
  (-1) semuanya ditangani Dijkstra standar; tidak ada pruning yang
  bisa salah.

## Kontrak file (jebakan brief)

Di grading stdin ditutup dan stdout tidak dibaca. Program membaca
`/input/<id>.in` (atau `$MAKEFUN_INPUT_DIR`) dan menulis
`/output/<id>.out` (atau `$MAKEFUN_OUTPUT_DIR`). stdin/stdout hanya
fallback dev lokal.

## Hasil uji

- 4 contoh publik kit: **EXACT MATCH** semua (ex1-brief, ex2-edges,
  ex3-single, p1-practice).
- 300 graf acak kecil vs Floyd-Warshall: 0 gagal.
- 150 graf acak menengah vs Dijkstra independen per query: 0 gagal.
- 11 edge case tangan (M=0, self-loop, siklus bobot 0, parallel edge,
  jawaban > 2^53, query berulang, s==t): semua OK.

## Benchmark (VM ini, Python 3.12; grader Python 3.13, cap di bawah)

| Kasus | Waktu | Cap |
|---|---|---|
| Practice (13.003 node, 27.207 edge, 10.000 query, 3 src) | 0,17–0,19 dtk proses penuh | 1,6 dtk |
| Max sintetis (25.000 node, 60.000 edge, 50.000 query, 3 src) | 0,40–0,44 dtk | 1,65 dtk |
| Rantai panjang (20.000 node, 10.000 query, 3 src) | 0,13 dtk | 1,65 dtk |
| Banyak source (150 komponen, 296 source) | 0,07–0,08 dtk | 1,2 dtk |
| Tanpa edge (1.000 node, 603 query) | 0,001 dtk | 0,6 dtk |
| Pasangan berulang (50.000 query, 25 pasang) | 0,28–0,32 dtk | 1,65 dtk |

Semua kasus ~4x di bawah cap. Program referensi butuh 0,28–0,40 dtk di
grader untuk test berat; solver ini berada di kelas kecepatan yang sama.
Peluang masuk 3 besar bergantung pada heat waktu melawan 9 kontestan
tercepat — kecepatan setara referensi memberi peluang nyata, tapi bukan
jaminan (bidang 4.555 entri).

## File

- `main.py` — solver (stdlib saja)
- `LICENSE` — MIT + SPDX
- `.makefun/freshness.json` — anchor drand round 34719945
