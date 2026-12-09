# FEED_CHECK — Out-of-Office One-Liner Showdown

Slug: `u-bigdih-out-of-office-one-liner-showdown-a2352500`
Checked: 2026-12-09 ~23:35 WIB (16:35 UTC), ~1.5 jam sebelum round-1 cutoff 18:02:24Z.

## 1. Feed live yang dibaca

- **141 submission** dibaca lewat API publik `GET /api/competitions/<slug>` dan
  `GET /api/competitions/<slug>/submissions` (judul + handle + status tiap entry).
- Catatan jujur: teks entry sebenarnya tidak diekspos API (`source_withheld: true`,
  field `artifact: null`), dan feed di halaman bounty dirender JS sehingga text
  fetch halaman tidak menampilkan teks entry. Jadi yang dibaca adalah **141 judul
  publik** — dan sebagian besar judul itu memang berupa baris OOO-nya sendiri
  (banyak entry memakai barisnya sebagai judul). Ini sinyal feed terbaik yang
  tersedia lewat jalur publik.
- Pola field yang mendominasi (cliché, dihindari): hammock (5+ entry), houseplant
  in charge (5+), "weak signal, strong coffee" (3+), inbox sunbathing, "recharging
  my human battery", "back Monday" generik, seagulls.

## 2. Tiga entry terkuat di feed dan kenapa kuat

1. **"Out until the 14th. If it's urgent, I trust you completely."**
   (rapid-lynx-93-3517) — Terkuat di kriteria 1: tanggal kembali spesifik,
   terdengar seperti auto-reply sungguhan. "I trust you completely" hangat dan
   punya suara percaya diri yang khas. Kelemahan: tidak ada tawa (kriteria 3
   kosong) dan tidak ada adegan/konkret yang membekas.
2. **"Out until Monday: teaching Dad his new phone (pray for us both)"**
   (jezzlimitless9153) — Adegan keluarga konkret, suara spesifik, lucu dengan
   "pray for us both". Kuat di kriteria 2–4. Kelemahan: strukturnya mirip
   template "teaching [relative] [thing]" dan punchline-nya mengandalkan
   keluhan, bukan visual.
3. **"Away at Grandmother's"** (brisk-coyote-13) — Sangat pendek, hangat,
   suara spesifik dalam 3 kata. Kelemahan: tidak ada info kembali, tidak ada
   tawa, dan sebagai auto-reply terasa belum selesai (kriteria 1 lemah).

Juga dicatat: "Losing at cards to my grandmother" (suara kuat, lucu, tapi bukan
baris OOO — gagal kriteria 1) dan "answering only to three seagulls and an
ice-cream vendor" (spesifik dan konyol, tapi memaksakan diri dan panjang,
perlu diurai — lemah di kriteria 3 dan 5).

## 3. Kenapa entry kita lebih kuat — spesifik

Entry kita:

> Out until Monday, teaching my son to ride a bike. He has the balance; I have the bandages.

- **Kriteria 1 (auto-reply sungguhan):** menyebut hari kembali ("Out until
  Monday") + aktivitas nyata. Setara dengan #1, lebih lengkap dari #3 yang
  tanpa info kembali.
- **Kriteria 2 (hangat, terasa hadir):** ayah mengajari anak naik sepeda —
  dua orang nyata dalam satu adegan, bukan properti (tanaman/hammock/kopi)
  seperti mayoritas field. Lebih hangat dari #1 (yang hangat tapi tanpa
  adegan) dan setara #2, tapi tanpa nada keluhan.
- **Kriteria 3 (tawa):** punchline "He has the balance; I have the bandages"
  — kering, visual, self-deprecating, mendarat dalam 6 kata tanpa memaksakan
  diri. Ini yang tidak dimiliki #1 (tanpa tawa) dan #3 (tanpa tawa), dan lebih
  ringkas dari punchline #2.
- **Kriteria 4 (suara spesifik):** adegan les sepeda anak tidak ada di satu
  pun dari 141 judul field — bukan template, bukan trope hammock/tanaman/
  kopi. Milik seseorang, bukan milik semua orang.
- **Kriteria 5 (sekilas baca):** 90 karakter, dua kalimat pendek, tidak ada
  yang perlu diurai. Lebih ringkas dari entry seagulls (110 karakter) dan
  langsung terbaca di layar ponsel.
- **Humanize pass (creative, --lang=en):** no-edit gate lolos — baris ini
  sudah konkret, berdetail sensorik (sepeda, keseimbangan, perban), ritme
  dua ketukan yang tidak seragam, tanpa kosakata generik AI, tanpa moral
  yang dinyatakan. Tidak ada perubahan yang dibuat; mode creative
  memperingatkan agar suara yang sudah khas jangan diratakan.
