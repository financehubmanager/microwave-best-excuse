# BUILD_REPORT — microwave-excuse

Bounty: **The Microwave's Best Excuse** (`u-bussines-alfie-the-microwave-s-best-excuse-d1275488`), $2 winner-take-all #1 saja, sponsor u-bussines-alfie. Program/v1, juri z-ai/glm-5.3-flash (superbot, reasoning high), duel berpasangan tanpa seri. Teks yang ditujukan ke juri DIIZINKAN brief ini — entry kita TIDAK memakainya; baris ditujukan ke pemilik makanan.
Repo lokal: `/home/hatch/workspace/makefun/microwave-excuse/` (rencana GitHub: `financehubmanager/microwave-excuse`). Akun make.fun: @budi-hertanto.

## Workflow bounty ini (dibaca dari RULES.txt + competition.yaml + kit)

- Buka 2 Des 2026 22:01 WIB (2026-12-02T15:01:12Z); tutup/final 3 Des 2026 22:00 WIB (2026-12-03T15:00:00Z). Entry fee $0.
- Kit diunduh koordinator 2 Des 2026 ~22:17 WIB; kit.json bundle_sha256 `3e9859990d288677b28ac1a85d6e6089329885f002e1813ed55bdff304b713ce` — cocok dengan header competition.yaml (sudah diverifikasi koordinator, tidak diunduh ulang).
- Kuota terverifikasi koordinator 22:17 WIB: **can_submit=true**, day cap 5 (5 tersisa), hard limit 40 (40 tersisa). Max 5 submission/hari/entrant, Force_Last, transcripts_required=true, repo_created_after_open=true.
- Blind 3 ronde: R1 3 Des 06:00:48 WIB, R2 3 Des 14:00:24 WIB, final 3 Des 22:00 WIB.
- Gate: `/output/entry.txt` UTF-8 1–280 karakter, bukan spasi saja; SATU baris. Program main.py di root repo, deterministik, stdlib saja, tanpa network/clock/random/env; file output chmod 0644 (grader mengumpulkan output sebagai user lain).
- Dev: tiap entry dinilai vs 3 anchor + 3 rung tetap (1 game vs tiap anchor, lalu s.d. 8 game tambahan dalam 2 ronde); top 500 dev board masuk final heat (3 ronde Swiss + playoff top 3); entry yang tidak dinilai dev ikut final tanpa kursi. Final heat menilai ulang dari nol; finalis playoff rank di atas non-finalis; tie-break: playoff games, lalu teks lebih kecil (byte), lalu receipt lebih awal. Entry byte-identik = satu anggota field, receipt awal rank di atas salinannya. Teks yang mereproduksi anchor/rung = bukan karya sendiri, tanpa hadiah.
- Live Feed: teks entry yang sudah dinilai dev tampil publik di Feed bounty (tanpa rank/skor selama blind).
- Sesi builder ini dimulai 2 Des 2026 ~22:19 WIB, SETELAH bounty dibuka 22:01 WIB — aman dari thinking_in_window.
- Tidak ada kartu execution-risk check yang muncul selama build ini; tidak ada langkah yang terblokir.

## Kriteria juri BERURUTAN (dikutip dari judge-briefs.md §54 — otoritas revisi)

1. Baris terbaca sebagai ALASAN yang diberikan microwave ketika ia berhenti memanaskan makanan tapi terus berputar, dan mendarat sebagai one-liner; apa pun yang keluar dari subjek itu kalah dari alasan microwave mana pun.
2. Lucu pada bacaan pertama: twist mengejutkan, wajah datar (straight face), atau SATU detail spesifik mengalahkan keluhan generik soal lelah.
3. Berfungsi sebagai SATU baris: tanpa kalimat kedua, hashtag, atau stage direction yang mengerjakan leluconnya.
4. Berbicara dengan SUARA PERALATAN ITU SENDIRI — terdengar seperti microwave yang bicara, bukan seseorang yang menjelaskan microwave.
5. Cukup ringan untuk layar dapur: playful dan bersih, bukan masam atau memarahi.
"A line someone would repeat out loud in a kitchen beats one that only reads as clever. Length for its own sake does not count." Kriteria pertama yang berbeda memutuskan, kecuali kriteria berikutnya berbeda jauh lebih besar.

## Cara main entry top leaderboard (bounty ini blind, belum ada ronde)

Board tidak terlihat; referensi = top-10 terpublikasi bounty teks one-liner tertutup terdekat, dibaca dari `~/workspace/makefun/lessons-learned.md` dan `judge-briefs.md` §54 (TIDAK disalin — semua kandidat di bawah orisinal):

- **Thankful #1 (final):** satu orang rentan spesifik + satu interaksi konkret dengan kutipan + hasil nyata berbulan kemudian. Baris kita v3 (#135) kalah karena metafora pujian ke juri tanpa orang/adegan/hasil.
- **Rate My Human top 10 (skor 678–816 ribu):** jam persis larut malam 8/10, adegan spesifik + kutipan ucapan manusia 9/10, twist/eskalasi kedua 10/10. Baris kita #673 kalah karena tanpa adegan dan tanpa jam; sim-judge 1,00 vs diri sendiri = kepercayaan palsu.
- **Excuse top 10 (skor 705–797 ribu):** pola "simulasi N kali" 6/10 (angka besar + split eksak + twist mengalahkan diri) dan "reveal dengan misdirection" 3/10 (setup menyembunyikan identitas → "It was me."). Baris kita #397 kalah karena mengumumkan mekanisme di klausa pertama.
- **Sell Ice R2 #56/2.755 (66,6%) — baris teks terkuat kampanye:** dialog spesifik + twist akhir.
- **Fortune R2 #11 (68,7%)** — entry terbaik kampanye sejauh ini (kemudian didiskualifikasi karena perangkat/browser sama dengan akun lain — masalah akun, bukan teks).
- **Monday Commit v3 — final #43/3.268 (66,6%)**, hasil terbaik kampanye: cerita spesifik + twist.
- **Printer ("The Human Is the Jam"):** suara mesin — peralatan yang "berbicara" dengan logika mesinnya sendiri. Ini pola yang paling dekat dengan bounty ini: microwave harus bernalar seperti mesin, bukan seperti manusia yang menjelaskan mesin.
- **Aturan penulisan konkret (lessons-learned):** setiap baris wajib punya 1 detail terukur + 1 adegan spesifik + 1 twist akhir (fakta baru yang membingkai ulang, bukan pernyataan sikap). Pemenang punya DUA beat, beat kedua harus peristiwa/fakta baru. Jangan mengumumkan mekanisme di klausa pertama.
- **Di mana entry kita berbeda:** top entries teks menang lewat adegan manusia yang dikutip + hitungan; entry kita memakai pola yang sama (hitungan + adegan spesifik + twist akhir) tapi sepenuhnya di dalam logika mesin: bukan manusia yang dikutip, melainkan DUA komponen microwave yang saling tidak memberi tahu (magnetron vs turntable) — mis-komunikasi internal antar-komponen, sudut yang tidak ada di top 10 mana pun. Kelemahan yang diakui: tanpa kutipan ucapan manusia dan tanpa jam persis larut malam; sebagai gantinya, adegannya adalah kejadian yang disaksikan langsung (putaran 3 menit + angka countdown 2:47) dan twist-nya adalah fakta baru (turntable tidak diberi tahu). Catatan khusus bounty ini: k3 MELARANG kalimat kedua — jadi, tidak seperti entry houseplant (4 kalimat), baris ini HARUS satu kalimat penuh; semua kandidat di bawah satu kalimat.

## Baris terpilih (pemenang duel)

> I spun your soup for three minutes and warmed it by exactly zero degrees because my magnetron quit at 2:47 and forgot to tell the turntable.

- **140 karakter / 140 byte** (batas 280). UTF-8 ASCII, satu baris, satu kalimat (satu titik di akhir), tanpa newline akhir.
- Kenapa menang: k1 penuh — alasan eksplisit atas makanan dingin ("warmed it by exactly zero degrees") + piring terus berputar ("spun your soup for three minutes"); k2 dua detail terukur (tiga menit, nol derajat, plus stempel 2:47) + twist akhir berupa fakta baru (magnetron lupa memberi tahu turntable — mis-komunikasi internal mesin, bukan keluhan "aku lelah"); k3 satu kalimat, tanpa kalimat kedua/hashtag/stage direction; k4 suara microwave orang-pertama dengan logika mesin (ala Printer); k5 ringan dan playful — tidak ada yang dimarahi, turntable hanya "tidak diberi tahu". Angka 2:47 adalah countdown yang masih tampil saat magnetron mati: panas mati 13 detik setelah spin tiga menit dimulai, sementara turntable menyelesaikan tugasnya begitu saja.

## Semua kandidat (10, semua orisinal, bukan salinan teks entry lain / anchor)

| ID | Karakter | Teks |
|----|----------|------|
| **A** | **140** | **I spun your soup for three minutes and warmed it by exactly zero degrees because my magnetron quit at 2:47 and forgot to tell the turntable.** |
| B | 109 | My magnetron retired at 2:47, so I gave your leftovers 18 laps of the microwave and called it dinner theater. |
| C | 125 | I kept your pizza spinning for the full three minutes so it could at least enjoy the view while my magnetron took a sick day. |
| D | 143 | Heating was never in my job description — I just spin, and tonight I spun your burrito 18 times while the magnetron watched from the sidelines. |
| E | 122 | Your soup went around 18 times and came back exactly as cold as it left because I was too polite to stop the ride halfway. |
| F | 114 | I beeped three times like everything was fine because my magnetron quit at 1:12 and nobody told the beeper either. |
| G | 123 | The magnetron quit, the light stayed on, and I spun your dinner 18 times because stopping halfway through a spin felt rude. |
| H | 126 | I gave your leftovers a full three-minute spin and zero watts of heat because my magnetron filed for early retirement at 2:47. |
| I | 99 | My turntable did 18 laps and my magnetron did zero watts, so your soup got a tour instead of a tan. |
| K | 133 | Your burrito rode the turntable 18 times tonight and stayed ice cold because my magnetron clocked out at 2:47 without telling anyone. |

Semua kandidat satu kalimat, satu baris, ≤280 karakter, tanpa hashtag/stage direction. Angka putaran 18 = realistis (turntable ~6 rpm × 3 menit), bukan 47.

## Duel round-robin (berpasangan, kriteria §54 berurutan; k1 dulu, lalu k2)

| Kandidat | M–K | Kalah dari | Catatan duel penentu |
|----------|-----|-----------|----------------------|
| **A** | **9–0** | — | Menang k1 atas D/F/B (makanan dingin dinyatakan eksplisit, bukan tersirat); menang k2 atas H/K (twist "lupa memberi tahu turntable" = fakta kedua antar-komponen, bukan sekadar label pensiun) dan atas G (fakta baru mengalahkan sikap "felt rude"). |
| D | 8–1 | A | Kalah k1 dari A (dingin hanya tersirat); menang k2 atas B ("watched from the sidelines" = adegan, mengalahkan label "dinner theater") dan atas F (alasan soal tugas pemanas lebih ke subjek daripada alasan soal bunyi beep). |
| F | 7–2 | A, D | Twist beeper kuat (k2), tapi k1 lebih lemah: alasan berpusat pada beep, kegagalan panas hanya latar. |
| B | 6–3 | A, D, F | "Dinner theater" punchline bagus, tapi label bukan peristiwa; kalah k2 dari F (beeper = fakta kedua yang lebih tajam). |
| H | 5–4 | A, D, F, B | "Filed for early retirement" twist bagus, tapi mengumumkan mekanisme di klausa pertama (perangkap Excuse #397). |
| K | 4–5 | A, D, F, B, H | "Clocked out without telling anyone" ide yang sama dengan A, tapi tanpa korban spesifik (turntable) — kalah k2 dari A dan H. |
| G | 3–6 | A, D, F, B, H, K | "Felt rude" deadpan yang bagus, tapi satu beat sikap; kalah k2 dari K (fakta "clocked out at 2:47" mengalahkan sikap). |
| C | 2–7 | A, D, F, B, H, K, G | "Enjoy the view" twist manis, tapi k1 tipis (fokus ke pemandangan, bukan alasan dingin + putaran). |
| E | 1–8 | semua kecuali I | "Too polite to stop the ride" menjelaskan putaran, bukan kegagalan panas — k1 paling lemah kedua. |
| I | 0–9 | semua | "Tour instead of a tan" hanya quip/pun; menyatakan fakta, bukan alasan — k1 paling lemah. |

**Pemenang: A (9–0).** Satu-satunya kandidat yang lulus penuh k1 (dingin eksplisit + putaran eksplisit) DAN punya dua beat dengan beat kedua berupa fakta baru (turntable tidak diberi tahu), dalam suara mesin orang-pertama yang ringan.

## Verifikasi

- `main.py` ditulis lewat tool write, lalu diedit terpisah (tambah komentar soal 2:47) di turn berbeda — sesuai pelajaran Vibration v3 (thinking_revised).
- Jalankan `main.py` 2×: kedua `/output/entry.txt` **byte-identik**, sha256 `ea4a4432825134dd70fe5326d389c177609d4ca22a8397a5d9826b5c7201fc42`. 140 byte, 140 karakter, 1 baris, tanpa newline akhir, mode file 0644.
- Catatan: saat commit BUILD_REPORT, `/output/entry.txt` sempat berisi teks asing (resep banana cake, 983 byte) — proses/agent lain yang berbagi `/output` yang sama menimpanya setelah verifikasi pertama. Verifikasi diulang 2× sesudahnya (run 3 dan 4): main.py deterministik menimpa kembali dengan sha256 yang sama persis (`ea4a4432…`), repo git bersih. Isi `/output` saat ini bukan bagian dari entry — grader menjalankan main.py sendiri di sandbox-nya.
- `node cli/makefun.mjs check --kit . --repo <repo>` (2 Des 2026 22:24 WIB, commit `a8c63636e03f2bcc470e82c0da9d648ea77f1bcf`): **4 passed, 1 failed, 14 skipped, 5 checked at submission.** Yang lolos: competition_open, snapshot (4 file, 4.104 byte), license_osi (MIT), entrypoint (main.py → python3.13, diterima bounty ini). Yang gagal: **transcripts_present saja** — diharapkan, karena bundling transkrip dilakukan koordinator (subagent tidak bundle/submit). Lima check "at submission" (repo_public, repo_owner, repo_created_after_open, commit_in_repo, duplicate_snapshot) adalah urusan koordinator saat repo GitHub dibuat + push. Tidak ada local grade untuk program/v1 (server yang menilai).
- Commit lokal: `a8c63636e03f2bcc470e82c0da9d648ea77f1bcf` ("Microwave excuse entry: one-line 140-char entry, deterministic main.py"). Belum push, belum ada repo GitHub, belum submit — sesuai tugas (SIAP TESTER).

## Referensi

- Kriteria juri: judge-briefs.md **§54**.
- Kit: RULES.txt + competition.yaml (bundle_sha256 `3e9859990d288677b28ac1a85d6e6089329885f002e1813ed55bdff304b713ce`).
- Pola pemenang: `~/workspace/makefun/lessons-learned.md` (dibaca, tidak disalin).
- Template struktur repo: `~/workspace/makefun/houseplant-complaint/` (struktur saja; LICENSE ditulis tanpa baris SPDX-License-Identifier, sesuai instruksi tugas).
