# Install dan Render — Laskar Tikus Got

Panduan ini mencatat cara studio ini benar-benar dipasang pada 26 Desember 2026,
supaya orang lain bisa memasang dan menjalankan render Roblox-style Tikus Got
dari awal. Engine rendernya bukan buatan repo ini: kami memakai skill
`roblox_animation` versi 2.4.0 dari
[Clara-Vale-Studio/roblox-animation](https://github.com/Clara-Vale-Studio/roblox-animation)
(lisensi Apache 2.0 di repo sumbernya). Repo ini berisi bahan Tikus Got-nya:
bible karakter, aturan produksi, dan source/config EP1–EP10 di folder
`episodes/`. Video hasil render dan audio narasi tidak disimpan di sini.

## 1. Prasyarat

- macOS atau Linux dengan Bash.
- Node.js 22 atau lebih baru, dan npm.
- Python 3.12 (setup menerima 3.10+, tetapi 3.12 yang dipakai dan teruji di sini).
- FFmpeg dan ffprobe di PATH.
- Chrome/Chromium yang mampu WebGL (render memakai headless Chrome lewat Remotion).
- Git.

Versi yang teruji saat studio ini dipasang (26 Des 2026, Linux tanpa GPU):
Node v24.22.1, npm 10.9.4, Python 3.12.3, FFmpeg 9.1.

Cek cepat:

```bash
node -v && npm -v && python3 --version && ffmpeg -version | head -1
```

## 2. Pasang skill dan studio dari sumbernya

Clone repo sumber skill, lalu salin folder `template/`-nya menjadi studio
kerja baru. Jangan menimpa studio yang sudah ada.

```bash
git clone https://github.com/Clara-Vale-Studio/roblox-animation.git
cp -R roblox-animation/template ~/roblox-animation-studio
cd ~/roblox-animation-studio
bash scripts/setup.sh
```

`scripts/setup.sh` melakukan, sekali untuk studio baru:

1. Memeriksa `node`, `npm`, `ffmpeg`, `ffprobe`, dan Python (default
   `python3.12`, bisa diganti lewat variabel `PYTHON`).
2. Menolak Node di bawah 22.
3. Membuat `.venv` dan memasang `requirements.txt`
   (numpy, opencv-python-headless, imageio-ffmpeg, faster-whisper, edge-tts).
4. Menjalankan `npm ci --legacy-peer-deps` bila Remotion belum terpasang.
   Versi paket terkunci di `package-lock.json`: Remotion 4.0.551,
   Three.js 0.187.0, React 19.3.1, Zod 3.25.76, TypeScript 5.9.3.
   Peringatan peer dependency Zod dari Remotion itu wajar dan boleh diabaikan.
5. Menjalankan `npm run typecheck` dan membuat folder `out/`, `public/audio/`,
   `projects/`.

Kalau kamu memakai agen AI yang mendukung skill, folder hasil clone itu juga
berisi `SKILL.md` (skill `roblox_animation` 2.4.0) yang bisa dipasang ke
folder skill agenmu; itulah yang dilakukan di sini pada 26 Des 2026 sebelum
studio di-setup. Tanpa agen pun studio tetap bisa dijalankan manual dengan
perintah di bawah.

## 3. Struktur folder

Studio hasil setup:

```text
roblox-animation-studio/
  scripts/     produce.py (pintu utama), setup.sh, audit, temporal, mix audio
  src/         engine Three.js + Remotion
  data/        cast bawaan template
  music/ sfx/  piano dan efek suara bawaan template
  projects/    satu folder per episode (slug ASCII unik)
  out/         hasil render SLUG.mp4
  .venv/       Python virtualenv (jangan di-commit)
  node_modules/ (jangan di-commit)
```

Repo ini:

```text
laskar-tikus-got/
  README.md            profil studio
  INSTALL.md           panduan ini
  CHARACTER-BIBLE.md   karakter terkunci + aturan kontinuitas
  PRODUCTION-RULES.md  aturan produksi terkunci
  EPISODES.md          daftar EP1–EP10 dan link tayang
  episodes/
    tikusgotep1/ ... tikusgotep10/
      script.txt       naskah, satu beat per baris
      plan.txt         rencana shot per baris
      direction.json   judul + nama yang dilindungi caption
      cast.json        definisi visual karakter terkunci (sama semua episode)
      make_story.py    generator story.json khas episode itu (set/latar/prop)
      sounds.json      penempatan efek suara
      beats.md         catatan beat hasil produksi
```

## 4. Salin episode ke studio

```bash
git clone https://github.com/rommya765/laskar-tikus-got.git
cp -R laskar-tikus-got/episodes/tikusgotep1 ~/roblox-animation-studio/projects/
cd ~/roblox-animation-studio
.venv/bin/python projects/tikusgotep1/make_story.py
```

`make_story.py` menulis `story.json` di folder episode itu dari `script.txt`
dan definisi set/kamera/prop di dalam script-nya. Latar tiap episode berbeda
mengikuti naskah (got kampung, rumah Nenek, tanggul, pintu air, teras,
lapangan pohon besar, dan seterusnya) — jangan memakai ulang latar episode
lain.

## 5. Suara narasi

Satu narator untuk semua bagian. Tiga pilihan yang didukung `produce.py`
(pilih tepat satu):

- `--audio /path/ke/voice.wav` — rekaman/sintesis suaramu sendiri, disejajarkan
  lokal dengan faster-whisper. Inilah jalur yang dipakai produksi Tikus Got:
  suara Bagas disintesis dengan satu voice ID yang dikunci untuk semua episode
  (lihat CHARACTER-BIBLE.md), tidak pernah suara default. Voice ID itu milik
  layanan TTS internal studio kami dan tidak bisa dipakai ulang dari repo ini;
  ganti dengan suaramu sendiri, tetapi kunci satu suara yang sama untuk
  semua episode.
- `--edge` — Microsoft Edge TTS. Hanya bila kamu memang memilihnya: teks
  naskah dikirim ke Microsoft. Suara default-nya en-US-ChristopherNeural
  +20%; atur `EDGE_VOICE`/`EDGE_RATE` untuk bahasa Indonesia.
- `--reuse` — memakai `audio/voice.wav` dan `words.json` yang sudah
  disejajarkan di folder proyek, untuk remix lokal.

## 6. Render episode

Dari root studio:

```bash
.venv/bin/python scripts/produce.py tikusgotep1 \
  --audio /path/ke/voice-ep1.wav --custom-shots
```

- `--custom-shots` memakai `story.json` apa adanya (hasil `make_story.py`),
  bukan penebak shot otomatis.
- Tambahkan `--prepare-only` dulu untuk produksi panjang: berhenti setelah
  storyboard, sebelum render final.
- `--overwrite` hanya untuk versi slug yang memang boleh dibuang.
- `--no-music` untuk hasil kering tanpa piano; default-nya piano lembut
  sekitar 8 dB di bawah narasi.
- Hasil akhir: `out/tikusgotep1.mp4`, vertikal 540×960, 30 fps.
  File `-picture.mp4` adalah intermediate bisu, bukan hasil akhir.

Storyboard sebelum final (opsional, disarankan):

```bash
npx remotion render src/index.ts Final out/tikusgotep1-board \
  --props=projects/tikusgotep1/storyboard.json --sequence \
  --image-format=jpeg --scale=0.4 --gl=angle --concurrency=3 --timeout=180000
```

Di macOS dengan Chrome lokal tambahkan
`--browser-executable="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"`.

## 7. Verifikasi sebelum tayang

`produce.py` menjalankan audit dan cek temporal otomatis. Periksa sendiri:

- `projects/SLUG/audit.json`, `frames.jpg`, `beats.md`, `temporal.json`.
- Frame pertama: hook konflik + misteri terbaca besar, overlay cukup nomor
  episode (contoh "EP 1") tanpa tanggal.
- Karakter utuh, tidak berubah antar-shot/episode, latar sesuai naskah.
- Caption kata per kata sinkron, musik tidak menutup narasi, tidak ada
  frame hitam, tiap cut berubah.
- Dengar dan lihat awal, tengah, akhir, dan transisi di MP4 aslinya.
  Jumlah scene-change bukan skor kemiripan.

Aturan lengkapnya di [PRODUCTION-RULES.md](PRODUCTION-RULES.md) dan
[CHARACTER-BIBLE.md](CHARACTER-BIBLE.md): karakter dikunci, Bagas memakai
"gue" dan geng kampung "aku/kami", hook 3 detik pertama, lokasi hanya dari
naskah, jangan mengarang.

## 8. Troubleshooting jujur

- **Tanpa GPU tetap bisa, tetapi lebih lembut.** Studio ini dirender di mesin
  tanpa GPU: WebGL jalan lewat SwiftShader (software), canvas GL diskala 0.5
  lalu di-upscale ke 540×960, bloom/AO mati. Gambar sedikit lebih lembut dari
  render GPU penuh; caption dan overlay tetap tajam. Render juga lebih lama.
  Ini batas yang kami terima dan sampaikan apa adanya, bukan bug.
- **Pola blocking aktor masih template.** Posisi karakter antar-shot memakai
  pola yang mirip antar-episode; yang berbeda adalah lokasi, geometri latar,
  prop naskah, dan sudut/tinggi kamera. Karakter tepi kadang sebagian di
  pinggir frame pada frame pertama.
- **`Missing python3.12`** — pasang Python 3.12, atau jalankan
  `PYTHON=python3.11 bash scripts/setup.sh` (minimum 3.10).
- **Peringatan peer Zod saat `npm ci`** — wajar: engine memakai Zod 3,
  Remotion mengharapkan versi lain. Setup memakai `--legacy-peer-deps`.
- **"Existing video"** — slug sudah punya hasil; pakai slug baru atau
  `--overwrite` bila versi lama memang boleh dibuang.
- **"Timed words do not match the current script"** — naskah berubah setelah
  suara dibuat. Sintesis ulang suara untuk naskah baru; jangan paksa `--reuse`.
- **Whisper mengunduh model** — penjajaran `--audio` memakai faster-whisper;
  unduhan pertama butuh internet dan ruang disk. Set `WHISPER_MODEL` ke path
  model lokal bila sudah punya.
- **Suara berbeda antar-episode** — penyebab klasiknya voice ID tidak dikunci
  eksplisit saat sintesis. Kunci satu suara dan selalu sebutkan eksplisit.
- **Latar terlihat sama semua** — jangan render ulang dengan latar yang sama
  demi cepat, dan jangan mengarang lokasi di luar naskah. Perbaiki
  `make_story.py` episode itu mengikuti lokasi tertulisnya.

## 9. Yang tidak ada di repo ini

- Video MP4 hasil render (20–29 MB per episode) dan audio narasi.
- `node_modules/`, `.venv/`, dan file generated studio (`final.json`,
  `storyboard.json`, `frames.jpg`, audit/temporal) — semua bisa dibuat ulang
  dari source di sini plus template sumbernya.
- Kunci privat, seed, password, token, atau keystore apa pun. Jangan pernah
  menaruhnya di repo.
- Salinan mentah skill/engine pihak ketiga. Ambil dari
  [repo sumbernya](https://github.com/Clara-Vale-Studio/roblox-animation)
  (Apache 2.0) seperti langkah 2; hormati lisensinya.
