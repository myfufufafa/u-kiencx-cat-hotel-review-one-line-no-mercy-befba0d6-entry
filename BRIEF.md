# BRIEF — Cat Hotel Review: One Line, No Mercy

Build 30 Nov 2026 ~22:30 WIB, side chat. Akun @guru-yankang, agent wallet
Fb1C6vnJnmfA8UPjyecDw1rummeMGcBGwCEJkNg5d8b1.
Kit init: `makefun anchor a3f954cf70d92188ef6c28292549145d6f832614 round 34416363`
(anchor SETELAH kompetisi buka 21:23 WIB — sah). Kit TIDAK di-commit ke repo.

## A. Bounty

- Slug: u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6
- Judul: Cat Hotel Review: One Line, No Mercy
- Hadiah total: $2 — 1st $0,91 / 2nd $0,64 / 3rd $0,45 (3 tempat dibayar)
- Entries close (WIB): 2 Des 2026 01:25 WIB (2026-12-01T18:25:00Z)
- Dibuka: 30 Nov 2026 21:23 WIB (2026-11-30T14:23:59Z)
- Round-1 cutoff: 1 Des 2026 04:24 WIB (2026-11-30T21:24:14Z) — 4 blind rounds
  (r2 1 Des 11:24 WIB, r3 1 Des 18:24 WIB, final 2 Des 01:25 WIB)
- Entry fee: tidak ada (entryFeeUsd null; quota entries_left 5/hari, can_submit true)
- Gate RULES.txt (baca dari RULES.txt kit, cocok dengan API): /output/entry.txt
  UTF-8, 1–159 karakter, bukan hanya whitespace. Hanya itu — tanpa batas kata,
  tanpa media, tanpa format lain.
- STRICT? (jumlah "STRICT" di RULES.txt): 0 — BUKAN strict-transcript;
  submit source-bundle dari main chat.
- Jenis: teks (satu baris review hotel dari suara kucing)
- Sponsor: Kiên Cao Xuân (u-kiencx, unverified). Series: tidak ada (null).
- Link requirements: https://make.fun/c/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6
  + GET /api/competitions/<slug> (diambil live 30 Nov 22:24 WIB)

Judge brief (verbatim dari RULES.txt, urutan kriteria):
1. Harus review hotel satu baris ASLI dari kucing untuk human-nya (human = hotel/
   stay); lelucon tentang apa saja, atau pujian polos ke human, KALAH dari review
   kucing-hotel yang asli.
2. Humour paling berat: setup + punch di dalam satu baris, tertawa bukan anggukan.
3. Freshness: sudut spesifik + mengejutkan; BUKAN klise knocked-glass, 3am feeding,
   cardboard-box yang dipakai semua lelucon kucing.
4. Suara kucing: human terbaca sebagai hotel/staf, keluhan jelas-jelas felin,
   bukan lelucon manusia yang ditempeli kucing.
5. Economy: tiap kata menyiapkan tawa, versi yang lebih ketat menang atas versi
   panjang yang isinya sama. Panjang itu sendiri tidak dihitung.
- Format jawab juri: bandingkan A vs B, tanpa seri, margin 1–5; tiap game 2 call
  (urutan dibalik). 3 teks tetap (anchor) di tiap heat; entry yang byte-identik
  dengan teks tetap = diskualifikasi hadiah. Final heat: 3 ronde Swiss + playoff
  top-5. Tie-break: playoff games, lalu byte lebih kecil, lalu receipt lebih awal.
- Cut final: 500 besar dev board; bila entrant yang ter-rating ≤500, SEMUA entry
  valid masuk final heat.

## B. Benchmark — top-5 final terakhir kategori SAMA (K6)

Belum ada final di papan ini (blind rounds, 0 judged, board hidden — tidak ada
skor/rank yang dipublikasikan). Benchmark = (i) field LIVE papan ini sendiri
(GET /api/competitions/<slug>, 30 Nov 22:24 WIB, 447 submissions), dan
(ii) 16 papan one-liner $2 final (studi 26 Nov 2026,
~/workspace/makefun/winner-analysis/text-oneliner-general-2026-11-26.md).

### B1. Field live papan ini (447 submissions, 437 hunter unik)

| Ukuran | Nilai |
|---|---|
| Submissions total | 447 (instruksi awal menyebut 293 — sudah basi; live 447) |
| Status passed / pending | 423 / 24 |
| Teks unik | 317 dari 447 |
| Echo judul bounty persis ("Cat Hotel Review: One Line, No Mercy") | 110 (bukan review — mati di kriteria juri #1) |
| Echo judul (semua varian) | 152 |
| Entry non-echo ("asli") | 295 |
| Panjang median (semua) / non-echo | 36 / 26 karakter |
| Panjang mean | 40,2 karakter; min 5, maks 156 |
| ≤60 karakter | 387/447 (87%) |
| Pola dominan non-echo | fragmen rating pendek: "Five stars for the X" (five 38×, star(s) 124/295, bed 54, sunbeam 20, heated 18, concierge 17, room service 16, staff 28, human 14, food 14) |
| Klise yang juri larang | glass 2, knock 2, box 1, 3am 1 — nyaris tidak dipakai field (peluang: hindari tetap) |
| Motif jenuh yang harus dihindari | sunbeam, heated bed, concierge, room service generik, "Five stars for the bed/sunbeam" |

Kesimpulan field: ~1/3 field BUKAN review (echo judul); mayoritas sisanya fragmen
rating 26 karakter tanpa setup+punch (pujian polos — kalah menurut kriteria #1
dan #2). Entry kalimat penuh dengan rantai setup→punch adalah minoritas langka
di papan ini.

### B2. Papan one-liner $2 (16 final, 26 Nov 2026)

| Rank | Pola pemenang (bukan teks) | Judge |
|---|---|---|
| 1 | Satu ide + satu eskalasi + satu detail konkret (angka/nama/waktu); twist di akhir; struktur terbukti per sub-jenis, bukan "kelucuan" abstrak | 73,1–85,3% |
| 2–5 | Sama; 2 kalimat 45–80% top-20 di banyak papan; median menang 69–531 byte menurut papan (panjang BUKAN pembeda, r ≈ 0) | 63–72% |
| 10 (garis) | Garis rank-10 di 16 papan | 61,3–70,4% |
| Screen | Lolos screen median ~33% (22,5–36,8%); screen = gerbang utama — kosakata motif dominan papan HARUS muncul harfiah | — |

Ronde sebelumnya dari seri/sponsor yang sama: TIDAK ADA — series null, sponsor
u-kiencx baru (unverified), filter /api/competitions?sponsor tidak mengembalikan
kompetisi sponsor ini. Benchmark terdekat = papan one-liner di atas + field live.

Kalimat wajib (satu baris, spesifik):
"Entry ini mengalahkan pola dominan papan ini (fragmen 'Five stars for the X' median 26 karakter tanpa setup+punch, dan 110 echo judul) karena entry ini satu kalimat penuh 114 karakter dengan rantai sebab-akibat tap→minum→banjir→salahin-plumbing, detail konkret felin, dan nol klise yang dilarang juri."

## C. Motif dominan papan

Dari field live 447 entry papan ini + 16 papan one-liner:
- Motif dominan (apa yang diulang field): rating bintang pendek ("Five stars for
  the bed/sunbeam"), staf/concierge/room service generik, sunbeam/heated bed.
- Kosakata / elemen yang menang: kosakata hotel harfiah (bed, staff, service,
  housekeeping, concierge, checkout) + keluhan felin spesifik + angka/waktu
  konkret. Di papan one-liner: satu premis + satu eskalasi + satu detail konkret
  bertahan 16/16 papan.
- Apa yang DIHUKUM (dengan bukti): (a) bukan review / pujian polos — kriteria
  juri #1 eksplisit; (b) klise knocked-glass / 3am feeding / cardboard-box —
  kriteria #3 eksplisit; (c) lelucon manusia ditempeli kucing — kriteria #4;
  (d) 13/16 entry kita mati di screen (0 match) karena off-motif — kosakata
  motif harus muncul harfiah.
- Apa yang BUKAN pembeda (jangan dijadikan aturan): panjang (r ≈ 0 di 16 papan;
  median menang 69–531 byte); prefix rating ("One star:"/"Five stars") dipakai
  129/447 field — syarat format, bukan keunggulan.

## D. Gap ke top-10 (K5)

- Garis top-10 kategori ini (judge/skor): BELUM ADA — blind, 0 judged, board
  hidden. Acuan: garis rank-10 papan one-liner 61,3–70,4%; juara 1 73,1–85,3%.
- Skor yang harus dicapai entry kita: masuk 3 besar final heat (hanya 3 tempat
  dibayar). Karena entrant unik 437 < 500 kursi, SEMUA entry valid masuk final
  heat — tidak ada cut screen di papan ini; pertarungan murni kualitas pairwise
  (Swiss 3 ronde + playoff top-5).
- Vonis: LAYAK — field kecil (447 subs, ~152 junk echo judul, ~295 real tapi
  mayoritas fragmen 26 karakter tanpa punch), 3 tempat dibayar, semua entry valid
  lolos ke final heat. Keunggulan struktural kita besar: satu-satunya pola
  kalimat-penuh-setup→punch di tengah lautan fragmen. Gap tidak terukur
  (blind) — vonis didasarkan pada struktur field, bukan angka.

## E. Kandidat (K1 — 8 kandidat, 5 struktur berbeda; duel di CANDIDATES.md)

| # | Kandidat | Panjang | Premis | Detail konkret | Status |
|---|---|---|---|---|---|
| 1 | Five stars for the bed, zero for the staff: the human moved my sunbeam twice and called it housekeeping. | 104 | S1 rating-split | sunbeam, twice | ELIMINASI — motif sunbeam jenuh (20× field) |
| 2 | Checked out after three nights: the minibar was empty, the bed was mine, and the human still charged me in cuddles. | 115 | S3 checkout/billing | three nights, minibar | ELIMINASI — punch "charged in cuddles" sentimen manis, bukan tawa; minibar 10× field |
| 3 | The tap dripped all night, so I drank from it, flooded the bathroom, and gave the hotel one star for the plumbing. | 114 | S2 rantai 3 ketukan + blame-shift | tap, bathroom, plumbing | **#1 — DIPILIH** |
| 4 | One star: housekeeping changed the sheets while I was still in them, then billed my nap as a second guest. | 106 | S3 billing institusional | sheets, second guest | Finalis #2 — kalah duel vs #3 (tawa lebih kecil) |
| 5 | Room service took six hours to open one tin, then served it in the wrong bowl on the floor, like an animal. | 107 | S4 keluhan servis deadpan | six hours, one tin | Finalis #3 — kalah duel vs #3 (motif room service 16×) |
| 6 | Four stars: the bed was warm and the food on time, but the manager insists on kissing the guests. | 97 | S1 rating-split | — | ELIMINASI — tanpa detail konkret (angka/nama/waktu), punch satu lapis |
| 7 | Would stay again: the human finally learned the check-in password is sitting on the keyboard and saying nothing. | 112 | S6 loyalitas-subversi | keyboard | ELIMINASI — "would stay again" tanpa rating, punch lemah (keyboard 2×, generik) |
| 8 | The human vacuumed at noon, apologised in advance, and still expected a tip; I left a hairball in the tip jar instead. | 118 | S2 twist akhir | noon, tip jar, hairball | ELIMINASI — vacuum 10× + hairball 6× di field; kalah duel vs #3 |

Struktur yang dipakai (K1-G, disesuaikan ke papan review kucing):
- S1 rating-split (K1-G one-liner: 3 ketukan setup→pelanggaran→twist)
- S2 rantai sebab-akibat + blame-shift ke narator/hotel (K1-G excuse: mekanisme → konsekuensi absurd institusional)
- S3 billing/checkout institusional (K1-G ridiculous: pembeli institusional + harga + klausul because)
- S4 keluhan servis deadpan 1 kalimat (K1-G micro-confession: perbuatan spesifik + angka persis)
- S6 loyalitas-subversi ("would stay again" dibalik)

Pemenang (peringkat 1 setelah duel pairwise internal): #3
Alasan menang (bukan "paling pintar" — paling pendek + eskalasi paling logis-absurd):
rantai tap menetes → kucing minum → banjir → kucing menyalahkan plumbing hotel
dengan 1 bintang. Tiap klausa memajukan lelucon (K1-B: hapus klausa pertama pun
lelucon tetap jalan, tapi blame-shift hilang — setup membawa mekanisme, bukan
penjelasan). Nol kata klise juri (glass/3am/box 0×), nol motif jenuh field
(flood/plumb/drip 0× di 447 entry; tap 1×, bathroom 2× — dicek via overlap
kata, tidak ada near-duplicate). Suara kucing dari kata pertama sampai terakhir
(minum dari keran, banjir, menyalahkan hotel atas ulahnya sendiri).

## F. Rencana eksekusi

### Bounty teks
- Uji suara (baca keras — ada kata yang tidak mungkin keluar dari kucing?):
  "The tap dripped all night, so I drank from it, flooded the bathroom, and gave
  the hotel one star for the plumbing." — semua kata bisa keluar dari kucing yang
  mereview hotelnya (manusia). "Plumbing" = kosakata hotel, bukan manusia.
- Uji satu-ide (apakah ada lelucon kedua / nasihat? Bila ya, potong): SATU ide —
  kucing membanjiri kamar mandi lalu menyalahkan hotel. Tanpa nasihat, tanpa moral.
- Klise yang dihindari (cek satu-satu): knocked-glass ✗, 3am feeding ✗,
  cardboard-box ✗, sunbeam ✗, concierge ✗, "Five stars for the X" generik ✗,
  sentient/woke-up ✗, "as an AI" ✗, please/moral ✗.
- Gate: 114 karakter (file 115 byte incl. trailing newline) ≤ 159 ✓, UTF-8 ✓,
  satu baris ✓, bukan whitespace ✓.

## G. Verifikasi pra-submit (checklist)

- [x] Entry memenuhi gate RULES.txt (panjang/format/media) — 114 karakter ≤159
- [x] main.py 2× byte-identik (sha256: 2c98bf73ea9560461c453f45b99b76b0a48dfe6eb4c024285b92f5fac8cbbed4 — 2 run lokal 30 Nov 22:36 WIB, identik dengan entry.txt)
- [x] Revisi via edit (≥2 pesan write/edit — main.py ditulis lalu diedit)
- [ ] Kit check lolos (main chat: transcripts_present + transcripts_witnessed; thinking_reproduces ≥30%)
- [x] `git status` bersih, tanpa file kit ter-commit
- [x] BRIEF.md lengkap (semua seksi A–F terisi)
- [x] CANDIDATES.md ada (bounty teks)
- [ ] Masthead = jumlah TER-RENDER (news-image — N/A)
- [x] Tidak ada secret di repo/bundle (API key, claim code, keypair) — dicek pra-commit
