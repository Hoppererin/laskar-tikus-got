# CHARACTER BIBLE — TIKUS GOT: OPERASI HARTA 1995 (TERKUNCI)

Aturan keras user: karakter dikunci, jangan berubah antar-shot maupun antar-episode.
Definisi visual di bawah ini adalah satu-satunya sumber kebenaran. Setiap episode
memakai `cast.json` yang sama persis (salin file ini + cast.json ke proyek episode
berikutnya, jangan desain ulang). Yang boleh berubah hanya ekspresi wajah, gestur,
posisi, dan kamera — bukan rambut, warna baju, tinggi, atau ciri khas.

## Cast terkunci (key cast.json, size = skala tinggi tetap)

| Karakter | Usia | size | Kulit | Rambut | Baju (warna kunci) | Celana / sepatu | Ciri khas |
|---|---|---|---|---|---|---|---|
| bagas | 13 | 0.92 | #c98a5e | sidePart hitam #191410 | kaos polos ORANYE #f2762e, lengan pendek cuff putih | celana pendek navy #25304a, sepatu putih | narator; satu-satunya oranye |
| dodi | 13 | 0.94 | #a96b43 | spikyTop hitam #14100c | kaos polos HIJAU #1f9d55, cuff kuning | celana panjang hitam #22252b, sepatu hitam | ketua gang, bawa buku kas (prop pencil/ticket) |
| sasa | 12 | 0.88 | #d9a27a | ponytail hitam #191410 | kaos garis MERAH-putih #d92838/#ffffff 4 band | celana pendek denim #2b4a7a, sepatu kuning #f2c230 | satu-satunya ponytail + merah |
| ucup | 12 | 0.86 | #8a5a3a | tufts cokelat gelap #241a12 | kemeja kotak KUNING #f2c230/#b97a1e | celana pendek cokelat #6a4a2a, sepatu cokelat | satu-satunya kuning kotak |
| nenek (Rukmini) | — | 0.90 | #b98562 | curly sanggul PERAK #e6e2da | atasan garis UNGU-lavender #7a4a9a/#e8d8f0 6 band, lengan panjang | rok/celana panjang ungu gelap #4a3a5a | satu-satunya rambut perak + ungu |
| nia (Neng Nia) | 8 | 0.68 | #d9a27a | bob hitam #191410 | kaos polos PINK #ef6fb0, cuff putih | legging teal #1e7a7a, sepatu putih | paling kecil; satu-satunya pink |
| vikri | 13 | 0.95 | #c98a5e | beanie hitam #14161c | varsity BIRU #2456c8 strip putih trim kuning, lengan panjang | celana abu #5a5f6a, sepatu hitam | rival; satu-satunya biru + beanie |
| pakmamat | — | 1.00 | #a96b43 | rainHat jerami #c8a86a | kaos polos PUTIH #f4f2ee lengan pendek | celana cokelat #6a5a4a | satu-satunya topi jerami + putih |

## Aturan kontinuitas

- Warna kunci tidak boleh dipakai karakter lain (oranye=Bagas, hijau=Dodi,
  merah garis=Sasa, kuning kotak=Ucup, ungu+perak=Nenek, pink=Nia,
  biru varsity=Vikri, putih+topi jerami=Pak Mamat).
- Tinggi relatif tetap: Pak Mamat > Vikri > Dodi > Bagas > Nenek > Sasa > Ucup > Nia.
- Catchphrase tetap: Bagas "Gue cuma anak kota yang salah alamat nasib.";
  Dodi "Tenang, semua sudah tercatat"; Sasa "Sasa gak pernah setengah-setengah";
  Ucup "Pertanyaannya… gorengannya mana?"
- Suara narator Bagas TERKUNCI semua episode: host TTS voice ID persis
  `avocado_v2:vg_id_m28` (Enthused Chalkboard, Indonesian — "Suara 4 bulat"
  pilihan user 26 Des 2026), selalu disintesis eksplisit dengan
  `--voice avocado_v2:vg_id_m28 --language id`. Jangan pakai suara default.
- Aturan kata ganti TERKUNCI semua episode: Bagas (termasuk narasi VO saat
  bicara tentang dirinya) memakai "gue"; geng kampung Dodi/Sasa/Ucup/Nia dan
  karakter lain memakai "aku/kami".
- Verifikasi tiap episode dari frames.jpg storyboard: tidak ada karakter yang
  berubah desain di tengah episode sebelum render final.
- Pola hook TERKUNCI semua episode: 3 detik pertama = konflik + misteri +
  teks besar di frame awal. Hook lisan mulai di detik pertama (baris pertama
  naskah langsung konflik+misteri episode itu) dan teks hook besar terbaca
  sejak frame pertama (prop `hook` di final-half.json, ±90 frame), tanpa
  mengorbankan sinkron caption kata-per-kata. Contoh EP1: "HP DISITA. /
  HARTA 1995 MUNCUL." EP2: "KUNCI GAGAL. / BUKU HILANG."
- Overlay episode TERKUNCI semua episode: cukup nomor episode saja,
  contoh "EP 3", tanpa tanggal dan tanpa teks tanggal cerita di frame mana
  pun. Hook besar tetap ada.
- Lokasi TERKUNCI sesuai naskah (user 26 Des 2026 malam: "jangan ngarang",
  "jangan halu lagi ya", "sesuai naskah", "bukan ambil enaknya"): latar tiap
  episode berbeda dan hanya memakai lokasi/properti yang tertulis di naskah
  episode itu. Jangan ciptakan tempat/properti/kejadian baru, jangan reuse
  latar episode lain apa adanya, jangan cuma ganti warna/overlay. Bila naskah
  tidak menyebut lokasi eksplisit, variasikan sudut kamera dan penataan
  properti yang sudah ada di naskah, lalu laporkan apa adanya.
  Dasar naskah: EP3 "got kampung jadi arena", "Sasa naik pagar",
  "kantong sampah cadangan"; EP4 "rumah nenek bau kue natal",
  "lampu natal berkedip", "foto lama"; EP5 "nenek membuka lemari",
  "kaleng biskuit tua", "air got naik menuju lapangan harta",
  "tanggul karung pasir"; EP6 "pintu air lama di ujung kampung",
  "tanggul baru", "mengintai warung Pak Mamat"; EP7 "buku itu di teras nenek",
  "lampu warung Pak Mamat", "gang buntu kampung"; EP8 "tanah lapangan retak",
  "dekat pohon besar", "sudut kotak besi berkarat".
