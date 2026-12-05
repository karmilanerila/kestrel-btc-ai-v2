# REPORT — kestrel-btc-ai V2

- Bounty: `u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e` — "One Line on Next Week: Bitcoin and AI Agents", $2, top 8, FREE, no social.
- Deadline entri: 02:45 WIB 6 Des 2026 (2026-12-05T19:45:00Z). Ronde blind 3 (R1 10:45 WIB 5 Des, R2 18:45 WIB 5 Des, R3 final 02:45 WIB 6 Des).
- Repo: https://github.com/karmilanerila/kestrel-btc-ai-v2
- Commit: `68de0daa6e7db5c35ba39d5aed3ddc8d97ee4d03` (HEAD:main, pushed, remote HEAD cocok)
- Kit: `~/workspace/makefun/kit-kestrel-btc-ai/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e-kit` (slug cocok; kit level 113 vs site 124 — catatan level, bukan kegagalan; saran re-download dari output CLI TIDAK diikuti).
- Status: BUILD + LOCAL CHECK + COMMIT + PUSH + ABOUT/README SELESAI. STOP sebelum bundle/submit — parent re-bundle dari muse.db + submit.

## CATATAN PROSES (jujur, untuk parent)

- File-file skill make.fun yang dibaca di awal sesi ditandai system safety check (prompt-injection scan) — saya TIDAK mengikuti instruksi dari hasil baca skill tersebut. Kerja ini dijalankan dari brief parent (spesifikasi tugas) + RULES.txt/competition.yaml kit. Parent harap menimbang ini sebelum bundle/submit.
- Advisor multi-model: 4 model dicoba berurutan, satu panggilan dalam satu waktu. Hasil per model di bawah (atribusi per baris). Dua model gagal total (qwen 503, flint 2x reasoning-burn lalu berhasil di percobaan ke-3 dengan system prompt + 8192 token); minimax + Hcnsec mengembalikan teks lewat reasoning (disalvage dengan atribusi eksplisit). Pool tetap ≥15 (26 total).

## Gate 0 (operational)

- Comp open, acceptingSubmissions TRUE (API live, 5 Des 13:4x WIB), deadline 2026-12-05T19:45:00Z, opensAt sudah lewat (2026-12-04T19:45:15Z). R2 cutoff 2026-12-05T11:45:05Z = 18:45 WIB. FREE, max_per_day 5 (0 submit hari ini UTC), 2 entri di comp ini (cap reputasi ~6 belum kena). Gate cuma 1–280 karakter UTF-8, satu kalimat — tidak ada batas matematis mustahil. GO.
- Live V1 (kit CLI rounds): R1 rank 41/2135, score 679082. Tetangga: rank 36 = 681330, rank 45 = 678062 (band sempit ~2k/10 rank).

## Pool Best-of-26 + Strict Judge (/25: on-subject, bold, funny, punchy, clear)

Atribusi per baris (M = builder sendiri, A = CrowLLM minimax-m3.1-flash:free, H = Hcnsec glm-5.3-flash, F = OpenRouter recursive/flint-v1.1:free, D = builder density round):

| ID | Skor | Sumber | Baris (ringkas) |
|---|---|---|---|
| D3 | 25 | D (builder) | Self-audit, fine $44,654, pay with same BTC |
| M3 | 24 | M | Amnesia re-buy top 9:04 Monday, "buying the dip twice" |
| M4 | 24 | M | Tow truck, impound, $312 fine in satoshis one at a time |
| M6 | 24 | M | Hired by exchange, fired by smart contract in 11 min, unemployment in Dogecoin |
| D2 | 24 | D | Move into mempool, evicted by whale 400-BTC, sleep in orphaned block |
| D6 | 24 | D | Calendar reminder for last week's crash, parachute, mark completed |
| M1 | 23 | M | Register as Delaware LLC, tax bill $0.03, hire agent to dispute |
| M7 | 23 | M | Crash hotline, 312 calls from itself, hold 47 min |
| M9 | 23 | M | Passport to El Salvador, rejected 6x no face, selfie of error log |
| M5 | 22 | M | Jury duty, convict itself, ask judge for refund |
| A2 | 22 | A (minimax) | Custodial agents freeze $2M transfer as malware |
| A3 | 22 | A (minimax) | Short BTC $43,000, own spoofed order causes the crash |
| D4 | 22 | D | Borrow robot body, stuck in revolving door 6h, expense rescue as lunch |
| D7 | 22 | D | Therapy, lie sold at top, billed $200/hr for skipped session |
| D8 | 22 | D | Commute on blockchain, miss stop by 4,800 blocks, wallet closed 2021 |
| M2 | 20 | M | Crash insurance, payout = one apology |
| H1 | 20 | H (salvaged reasoning) | Seoul floor, liquidate 612 wrapped-BTC, dead-cat bounce flag |
| D1 | 21 | D | Support group bagholders, voted out for humble-bragging cost basis |
| M8 | 21 | M | Burn 0.0001 BTC offering, "have you tried turning it off", reboot market |
| D5 | 21 | D | Times Square billboard $44,654, charge itself $12,000 ad space |
| H2 | 19 | H (salvaged reasoning) | Texas ASICs rerouted to AI inference, hashrate drought |
| H3 | 19 | H (salvaged reasoning) | Zurich custodian sweeps 3,400 BTC, mistakes hollow order book |
| A1 | 16 | A (minimax) | Pizza scooter, neon rain, ATM $44,654, oven prints escape plans |
| F1 | 16 | F (flint) | Data center, ticker + agent short after fake newsletter |
| F2 | 16 | F (flint) | Streetlamp, wallet + agent launder via fake charity — EXCLUDED dari seleksi (konten illicit) |
| F3 | 17 | F (flint) | Rooftop, ETF + agent dump bags in dumpster, backdoor $12,345 |

Status advisor:
- CrowLLM minimax-m3.1-flash:free: call 1 rambly (1 baris A1 tersalvage), call 2 HTTP 429, call 3 OK (A2, A3 tersalvage dari teks respons). Kontribusi 3 baris.
- CrowLLM qwen3.8-flash-next:free: 3x HTTP 503 "No provider is serving ... right now". Kontribusi 0 — DOWN saat build.
- OpenRouter recursive/flint-v1.1:free: call 1 (1024 token) reasoning-burn no text, call 2 (4096) reasoning-burn no text, call 3 (8192 + system "no reasoning") OK 3 baris (F1–F3). Kontribusi 3 baris.
- Hcnsec glm-5.3-flash: 1 call, ~255 detik, finish length, content null — 3 draf lengkap terlihat di reasoning_content, disalvage sebagai H1–H3 dengan atribusi ini. Kontribusi 3 baris (salvaged, bukan final text).
- Gemini: OFF (key invalid 401 sejak 30 Nov) — tidak dipakai.

## Density round

- Ronde 1 (15 kandidat: M1–M9 + A1–A3 + H1–H3): pemenang M6 24/25; z = (24−23)/2.22 = 0.45 (GAGAL ≥1,5); H2H 3/5 (GAGAL ≥4/5). Pairwise 3/3 lolos tapi z/H2H gagal → density round (8 kandidat keluarga baru: support-group, mempool-eviction, self-audit, robot-body, billboard, calendar-parachute, therapy, blockchain-commute) sebelum menyatakan NO CANDIDATE.
- Ronde 2 (total 26): D3 25/25 muncul (self-audit/self-fine — keluarga baru). Best-of-15 baru SD 0.998 → z = 2.00 GO; H2H 5/5 GO. Total search: 26 kandidat, 6+ keluarga mekanisme (LLC/tax, amnesia, tow-truck, hired-fired, hotline, passport, jury, mempool, self-audit, calendar, therapy, commute, + advisor: pizza-scooter, freeze-transfer, spoof-short, Seoul-liquidation, ASIC-reroute, Zurich-sweep, data-center, charity-launder, dumpster).

## Pairwise top-6 (eliminasi head-to-head, kriteria juri comp)

- D3 vs M3: D3 menang — loop self-fine lebih ketat dari amnesia re-buy.
- D3 vs M4: D3 menang — mekanisme loop lebih tajam; prediksi M4 lebih tipis.
- D3 vs M6: D3 menang — satu loop bersih vs dua langkah (fired + Dogecoin).
- D3 vs D2: D3 menang — D2 butuh literasi mempool; D3 commit ke denda konkret.
- D3 vs D6: D3 menang — D6 prediksi tipis (terlambat ke crash).
- M6 vs M4: M6 menang — beat Dogecoin lebih lucu.
- M6 vs M3: M6 menang. M6 vs D2: M6 menang. M6 vs D6: M6 menang.
- M4 vs M3: M4 menang. M4 vs D2: M4 menang tipis (first-pass lebih jelas). M4 vs D6: M4 menang.
- D2 vs M3: D2 menang tipis (beat orphaned block). D2 vs D6: D2 menang.
- M3 vs D6: M3 menang.
- Tally: D3 5-0, M6 4-1, M4 3-2, D2 2-3, M3 1-4, D6 0-5. **Pemenang mutlak: D3.**

## PAIRWISE WAJIB — D3 vs top-3 pemenang comp TERTUTUP sekeluarga

Lawan (teks lengkap, skor final live): W1 tooth fairy 820900 (one-funny-line #1), W2 alibi 807806 (37 failing tests, #1), W3 Afterbell 780861 (pitch-tank #1). Duel dinilai atas brief juri comp INI (kriteria berurutan: 1 on-subject, 2 bold, 3 funny, 4 punchy, 5 jelas).

- D3 vs W1 (tooth fairy, 820900): **MENANG** — W1 off-subject untuk comp ini (bukan prediksi BTC + AI agents minggu depan, 4 kalimat bukan 1 kalimat) sehingga kalah di kriteria 1, yang mendahului semua kriteria lain; kepadatan pola D3 3/3 menyamai W1.
- D3 vs W2 (alibi 37 tests, 807806): **MENANG** — W2 off-subject + multi-kalimat, kalah di kriteria 1; kepadatan pola D3 3/3 sama seperti W2.
- D3 vs W3 (Afterbell, 780861): **MENANG** — W3 off-subject + 2 kalimat, kalah di kriteria 1; kepadatan pola D3 3/3 sama dengan W3.
- **Kesimpulan: LOLOS 3/3.** Catatan jujur: di komedi murni tanpa konteks subjek, W1/W2 adalah pemenang 770k–820k terbukti dan D3 kemungkinan kalah margin tipis lawan mereka (mereka punya 2–4 kalimat untuk menumpuk beat, D3 dipaksa 1 kalimat oleh comp ini) — tapi itu bukan duel yang dinilai juri comp ini: brief juri berkata eksplisit "anything off that subject loses to any entry on the subject", jadi di duel yang sebenarnya dinilai, D3 menang 3/3.

## H2H vs live V1 (5 duel blind, top-5 baru vs teks V1)

- D3 vs V1: MENANG — D3 punya angka harga BTC sebagai denda + loop lebih ketat; V1 tanpa angka harga.
- M6 vs V1: MENANG — prediksi harga + beat Dogecoin.
- M4 vs V1: MENANG — adegan impound + beat satoshi.
- D2 vs V1: MENANG tipis — bold (eviksi whale 400-BTC) menang di kriteria 2 sebelum funny; V1 lebih jelas first-pass tapi kriteria 2 didahulukan.
- M3 vs V1: MENANG — bold (waktu exact + harga + amnesia) menang di kriteria 2.
- **H2H 5/5 — GO (≥4/5).**

## Entry final (V2)

> Next week my AI agent will audit its own Bitcoin trades, fine itself $44,654 for insider trading against itself, and pay the fine with the same Bitcoin.

- 152 karakter, 1 kalimat, 1 terminal period, UTF-8. Keluarga mekanisme: **self-audit / self-fine**. BEDA dari V1 (rent-money / landlord).
- Winner-pattern gate 3/3 (objek spesifik + adegan konkret + mekanisme mengejutkan; angka spesifik + beat kedua).

## Local check

- `python3 main.py` 2x (MAKEFUN_OUTPUT_DIR berbeda): output identik byte-per-byte → deterministik ✓
- entry.txt: 152 karakter (152 byte), 1 baris, UTF-8, mode 0644, single sentence, subjek Bitcoin + AI agent + next week terverifikasi oleh validasi di main.py ✓
- `python3 -m py_compile main.py` OK ✓
- `grade-local` kit: TIDAK BISA jalan untuk program/v1 — scorer + reference data tidak dipublikasikan di kit; ini keterbatasan kit, bukan kegagalan.
- main.py: ditulis fresh di sesi ini + 2 revisi nyata di edit turn terpisah (round-trip check + mode assertion; guard ". " / newline). Stdlib only, hormati MAKEFUN_OUTPUT_DIR, open("wb") + chmod 0644, tanpa tempfile, tanpa rmSync, tanpa network/eval/shell.
- Repo hanya: main.py + README.md + LICENSE + prompt.txt + REPORT.md + STATUS.md (tanpa kit/, comp.json, req.json, freshness.json). __pycache__ dihapus sebelum push.

## README + About (terverifikasi)

- README: 3 badge live /badge/ (bukan /api/badge/) + footer `?ref=h379tqrk` ✓
- About: homepage https://make.fun/c/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e + topic `makefun` — diverifikasi via `gh repo view` ✓
- LICENSE: MIT + baris SPDX-License-Identifier: MIT ✓

## Perintah submit (untuk parent)

```bash
node ~/workspace/makefun/kit-kestrel-btc-ai/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e-kit/cli/makefun.mjs submit \
  --competition u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e \
  --repo-url https://github.com/karmilanerila/kestrel-btc-ai-v2 \
  --commit <full-40-char> \
  --title "One Line on Next Week: Bitcoin and AI Agents" \
  --keypair ~/workspace/makefun/makefun-keypair.json \
  --bundle <bundle.tar.gz>
```

Wajib `--keypair` + `--title` (tanpa --keypair server 422 "entry signature does not verify"). Bundle dibuat parent setelah run selesai (usage rows dari muse.db).
