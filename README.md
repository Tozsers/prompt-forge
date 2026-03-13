# ⚒️ Prompt Forge

**English** | [Magyar](#magyar)

A self-hosted web app for organizing, managing and exporting AI image generation prompts. Works with Midjourney, Stable Diffusion, Leonardo.ai, DALL-E and any other AI image generator.

![Python](https://img.shields.io/badge/python-3.8+-blue?style=flat-square) ![Flask](https://img.shields.io/badge/flask-3.0-green?style=flat-square) ![SQLite](https://img.shields.io/badge/sqlite-3-lightblue?style=flat-square) ![License](https://img.shields.io/badge/license-MIT-orange?style=flat-square)

---

## Features

| Feature | Description |
|---------|-------------|
| 📋 **Browse & Search** | Real-time search across all prompts |
| 🗂️ **Categories** | Organize prompts into collections |
| 🏷️ **Tags** | Multi-tag system with sidebar filter |
| ⚡ **Prefix / Suffix injection** | Append style tokens to every prompt on export |
| ⬆️ **Import** | Import from .txt file (one prompt per line) — drag & drop |
| ⬇️ **Export** | Export filtered prompts to .txt with prefix/suffix applied |
| 🖼️ **Image preview** | Optional image URL per prompt |
| 🎲 **Demo data** | Load sample prompts to get started |
| 🌐 **EN / HU** | English and Hungarian UI (toggle in header) |

---

## What is prefix/suffix injection?

The killer feature. Set a global style string once — it gets appended to every prompt automatically on export.

**Example:**

Set suffix: `Pixar animation style, 3D render, ultra-detailed, 8K, --ar 16:9 --v 6.0`

Your prompt: `A sunset over mountains, golden hour`

Export result: `A sunset over mountains, golden hour, Pixar animation style, 3D render, ultra-detailed, 8K, --ar 16:9 --v 6.0`

No more copy-pasting style tokens into 100 prompts manually.

---

## Requirements

- Python 3.8+

---

## Installation

```bash
git clone https://github.com/Tozsers/prompt-forge
cd prompt-forge
python3 -m venv venv
venv/bin/pip install -r requirements.txt
```

---

## Usage

```bash
./start.sh
```

Open **http://localhost:7920**

`start.sh` creates the virtual environment and installs dependencies automatically on first run.

---

## Import format

Create a `.txt` file with one prompt per line:

```
A breathtaking sunset over mountains, golden hour, cinematic
Cyberpunk street at night, neon lights, rain reflections
A cozy library with floor-to-ceiling bookshelves, candlelight
```

Drag and drop the file into the Import dialog, or paste text directly.

---

## Export format

Exports to plain `.txt`, one prompt per line, with prefix/suffix applied if set. The export respects your current filters (category, tag, search query).

---

## Desktop shortcut (Linux)

```bash
cp prompt_forge.desktop ~/Desktop/
chmod +x ~/Desktop/prompt_forge.desktop
```

---

## License

MIT

---
---

<a name="magyar"></a>

# ⚒️ Prompt Forge — Magyar leírás

Egy saját szerveren futó webalkalmazás AI képgenerálási promptok szervezéséhez, kezeléséhez és exportálásához. Működik Midjourney, Stable Diffusion, Leonardo.ai, DALL-E és bármilyen más AI képgenerátorral.

---

## Funkciók

| Funkció | Leírás |
|---------|--------|
| 📋 **Böngészés & Keresés** | Valós idejű keresés az összes promptban |
| 🗂️ **Kategóriák** | Promptok gyűjteményekbe szervezése |
| 🏷️ **Tagek** | Többtagos rendszer oldalsáv-szűrővel |
| ⚡ **Prefix / Suffix injekció** | Stílus tokenek automatikus hozzáfűzése exportnál |
| ⬆️ **Import** | Importálás .txt fájlból (soronként egy prompt) — drag & drop |
| ⬇️ **Export** | Szűrt promptok exportálása .txt-be, prefix/suffix-szel |
| 🖼️ **Kép előnézet** | Opcionális kép URL promptonként |
| 🎲 **Demo adatok** | Minta promptok betöltése induláshoz |
| 🌐 **EN / HU** | Angol és magyar felület (váltás a fejlécben) |

---

## Mi a prefix/suffix injekció?

A fő funkció. Egyszer beállítasz egy globális stílus szöveget — exportnál automatikusan hozzáfűzi minden prompthoz.

**Példa:**

Suffix beállítva: `Pixar animációs stílus, 3D render, ultra-részletes, 8K, --ar 16:9 --v 6.0`

A promptod: `Naplemente a hegyeken, aranyszín fény`

Export eredmény: `Naplemente a hegyeken, aranyszín fény, Pixar animációs stílus, 3D render, ultra-részletes, 8K, --ar 16:9 --v 6.0`

Nem kell többé kézzel 100 promptba bemásolni a stílus tokenieket.

---

## Követelmények

- Python 3.8+

---

## Telepítés

```bash
git clone https://github.com/Tozsers/prompt-forge
cd prompt-forge
python3 -m venv venv
venv/bin/pip install -r requirements.txt
```

---

## Használat

```bash
./start.sh
```

Nyisd meg a **http://localhost:7920** címet.

A `start.sh` az első indításkor automatikusan létrehozza a virtual environment-et és telepíti a függőségeket.

---

## Import formátum

Hozz létre egy `.txt` fájlt, soronként egy prompttal:

```
Lenyűgöző naplemente a hegyeken, aranyszín fény, mozis
Kiberpunk utca éjjel, neon fények, esőtükröződések
Hangulatos könyvtár, padlótól mennyezetig könyvespolcok, gyertyafény
```

Húzd be a fájlt az Import ablakba, vagy illeszd be közvetlenül a szövegdobozba.

---

## Export formátum

Sima `.txt` fájlba exportál, soronként egy prompt, prefix/suffix-szel ha be van állítva. Az export figyelembe veszi az aktuális szűrőket (kategória, tag, keresési szó).

---

## Asztali ikon (Linux)

```bash
cp prompt_forge.desktop ~/Desktop/
chmod +x ~/Desktop/prompt_forge.desktop
```

---

## Licenc

MIT — szabadon használható, módosítható és terjeszthető.
