**English** | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Español](README.es.md) | [Português](README.pt.md) | [Français](README.fr.md) | [Deutsch](README.de.md)

# Awesome MAI Voice Prompts: Microsoft MAI-Voice-2.1 & Flash

**[Generate speech with Gemini 3.8 Flash TTS on Freebeat · Free credits at signup →][freebeat]** <!-- freebeat -->

Freebeat is the one-click place to generate speech today. This collection has 36 copy-ready recipes for Microsoft AI’s MAI-Voice-2.1 (expressive, long-form) and MAI-Voice-2.1-Flash (low latency), with voices, supported styles, text and use cases across many locales. MAI-Voice-2.1 is coming to Freebeat next.

Browse, bookmark and copy exact MAI-Voice-2.1 settings for fal. MAI-Voice-2.1 is coming to Freebeat next.

| Freebeat (live today) | This README (MAI settings) |
| --- | --- |
| [Generate speech with Gemini 3.8 Flash TTS on Freebeat][freebeat] · Free credits at signup | Read the spoken text and choose the listed voice, style and output format on fal. |

## Model facts

MAI-Voice-2.1 and MAI-Voice-2.1-Flash use the same inputs. `text` accepts 1–5,000 characters. `voice` is one of 97 IDs in 28 locales and 23 languages, and its locale prefix sets the spoken language. `style` is optional, but every voice supports its own subset of 33 styles. `output_format` is `mp3`, `wav` or `ogg_opus`, all 24 kHz mono. The expressive model is for long-form speech, while Flash targets low latency. On fal, the price is $22 / $15 per 1M characters. The models were released on Microsoft Foundry on 2026-10-01 and became available on fal on 2026-12-21.

Exact MAI recipes link to the fal playground. Freebeat does not run MAI-Voice yet. Use the live Gemini 3.8 Flash TTS tool above today.

## Browse recipes

- [Narration & audiobooks](#narration) (4)
- [Ads & promos](#ads) (4)
- [Podcasts](#podcast) (4)
- [Characters & game roles](#character) (4)
- [Multilingual demos](#dialect-multilingual) (4)
- [Customer service](#customer-service) (4)
- [Education & explainers](#education) (4)
- [Social video voiceovers](#social-video) (4)
- [Emotion control](#emotion-control) (4)

Published examples keep the provider wording and settings. Freebeat original recipes are labelled. Spoken text and MAI input fields stay fixed in every edition.

<a id="narration"></a>
## Narration & audiobooks

<a id="recipe-the-night-train"></a>
### The Night Train

`mai-voice-2.1` · `en-US-Grant` · `audiobook` · `English` · `mp3`

[Spoken text file](data/prompts/the-night-train.txt) · **[Generate speech with Gemini 3.8 Flash TTS on Freebeat · Free credits at signup →][freebeat]** <!-- freebeat --> · Freebeat original recipe · Freebeat · Microsoft AI · [microsoft/mai-voice-2.1/text-to-speech](https://fal.ai/models/microsoft/mai-voice-2.1/text-to-speech)

**Why it works**  
A long-form arc with a quiet reveal gives the narrator room to sustain attention.

<details>
<summary>Copy recipe</summary>

**Spoken text**

```text
By the time the night train reached the coast, everyone in the carriage was asleep except Mara. She had been watching the lights in the villages go out, one by one. Then the window went black, and for the first time all evening she could see who was sitting behind her.
```

**MAI inputs**

```json
{
  "text": "By the time the night train reached the coast, everyone in the carriage was asleep except Mara. She had been watching the lights in the villages go out, one by one. Then the window went black, and for the first time all evening she could see who was sitting behind her.",
  "voice": "en-US-Grant",
  "style": "audiobook",
  "output_format": "mp3"
}
```

</details>


<a id="recipe-winter-light"></a>
### 冬日的光

`mai-voice-2.1` · `zh-CN-Harper` · `audiobook` · `Chinese` · `mp3`

[Spoken text file](data/prompts/winter-light.txt) · **[Generate speech with Gemini 3.8 Flash TTS on Freebeat · Free credits at signup →][freebeat]** <!-- freebeat --> · Freebeat original recipe · Freebeat · Microsoft AI · [microsoft/mai-voice-2.1/text-to-speech](https://fal.ai/models/microsoft/mai-voice-2.1/text-to-speech)

**Why it works**  
短句和画面感适合有声书开场，中文 locale 直接决定 spoken language。

<details>
<summary>Copy recipe</summary>

**Spoken text**

```text
清晨的雪还没有停，窗台上已经积了一层薄薄的白。她把热茶放在桌角，等第一束阳光穿过树枝。
```

**MAI inputs**

```json
{
  "text": "清晨的雪还没有停，窗台上已经积了一层薄薄的白。她把热茶放在桌角，等第一束阳光穿过树枝。",
  "voice": "zh-CN-Harper",
  "style": "audiobook",
  "output_format": "mp3"
}
```

</details>


<a id="recipe-monsoon-letter"></a>
### The Monsoon Letter

`flash` · `hi-IN-Grant` · `audiobook` · `English` · `mp3`

[Spoken text file](data/prompts/monsoon-letter.txt) · **[Generate speech with Gemini 3.8 Flash TTS on Freebeat · Free credits at signup →][freebeat]** <!-- freebeat --> · Freebeat original recipe · Freebeat · Microsoft AI · [microsoft/mai-voice-2.1/flash/text-to-speech](https://fal.ai/models/microsoft/mai-voice-2.1/flash/text-to-speech)

**Why it works**  
A restrained literary passage benefits from the audiobook style and a measured Flash voice.

<details>
<summary>Copy recipe</summary>

**Spoken text**

```text
When the monsoon reached the old station, the letter was already waiting beneath the clock. Arjun read it once, folded it twice, and stepped into the rain.
```

**MAI inputs**

```json
{
  "text": "When the monsoon reached the old station, the letter was already waiting beneath the clock. Arjun read it once, folded it twice, and stepped into the rain.",
  "voice": "hi-IN-Grant",
  "style": "audiobook",
  "output_format": "mp3"
}
```

</details>


<a id="recipe-olive-grove"></a>
### A Morning in the Olive Grove

`flash` · `pt-BR-Harper` · `narrator` · `Portuguese` · `mp3`

[Spoken text file](data/prompts/olive-grove.txt) · **[Generate speech with Gemini 3.8 Flash TTS on Freebeat · Free credits at signup →][freebeat]** <!-- freebeat --> · Freebeat original recipe · Freebeat · Microsoft AI · [microsoft/mai-voice-2.1/flash/text-to-speech](https://fal.ai/models/microsoft/mai-voice-2.1/flash/text-to-speech)

**Why it works**  
The narrator style keeps the Portuguese travel scene clear while leaving space for its reflective cadence.

<details>
<summary>Copy recipe</summary>

**Spoken text**

```text
O sol ainda toca as folhas de oliveira quando a aldeia acorda. No caminho para casa, cada passo parece guardar uma história antiga.
```

**MAI inputs**

```json
{
  "text": "O sol ainda toca as folhas de oliveira quando a aldeia acorda. No caminho para casa, cada passo parece guardar uma história antiga.",
  "voice": "pt-BR-Harper",
  "style": "narrator",
  "output_format": "mp3"
}
```

</details>


<a id="ads"></a>
## Ads & promos

<a id="recipe-music-video-intro"></a>
### Midnight Signal · Music Video Intro

`flash` · `en-US-Olivia` · `excited` · `English` · `mp3`

[Spoken text file](data/prompts/music-video-intro.txt) · **[Generate speech with Gemini 3.8 Flash TTS on Freebeat · Free credits at signup →][freebeat]** <!-- freebeat --> · Freebeat original recipe · Freebeat · Microsoft AI · [microsoft/mai-voice-2.1/flash/text-to-speech](https://fal.ai/models/microsoft/mai-voice-2.1/flash/text-to-speech)

**Why it works**  
A clean three-beat build makes a strong opening card for a music video.

<details>
<summary>Copy recipe</summary>

**Spoken text**

```text
Tonight, the city is a stage. Turn the lights down, turn the music up, and follow the signal into the night.
```

**MAI inputs**

```json
{
  "text": "Tonight, the city is a stage. Turn the lights down, turn the music up, and follow the signal into the night.",
  "voice": "en-US-Olivia",
  "style": "excited",
  "output_format": "mp3"
}
```

</details>


<a id="recipe-freebeat-creator-read"></a>
### 让灵感先开口

`flash` · `zh-CN-Mei` · `joyful` · `Chinese` · `mp3`

[Spoken text file](data/prompts/freebeat-creator-read.txt) · **[Generate speech with Gemini 3.8 Flash TTS on Freebeat · Free credits at signup →][freebeat]** <!-- freebeat --> · Freebeat original recipe · Freebeat · Microsoft AI · [microsoft/mai-voice-2.1/flash/text-to-speech](https://fal.ai/models/microsoft/mai-voice-2.1/flash/text-to-speech)

**Why it works**  
The two-sentence ad read moves from promise to action with a bright Mandarin delivery.

<details>
<summary>Copy recipe</summary>

**Spoken text**

```text
把一首歌变成一支真正属于你的音乐视频。选好音乐，写下感觉，剩下的交给 Freebeat。
```

**MAI inputs**

```json
{
  "text": "把一首歌变成一支真正属于你的音乐视频。选好音乐，写下感觉，剩下的交给 Freebeat。",
  "voice": "zh-CN-Mei",
  "style": "joyful",
  "output_format": "mp3"
}
```

</details>


<a id="recipe-saas-product-demo"></a>
### Presentamos tu próximo ritmo

`flash` · `es-ES-Marta` · `encouraging` · `Spanish` · `mp3`

[Spoken text file](data/prompts/saas-product-demo.txt) · **[Generate speech with Gemini 3.8 Flash TTS on Freebeat · Free credits at signup →][freebeat]** <!-- freebeat --> · Freebeat original recipe · Freebeat · Microsoft AI · [microsoft/mai-voice-2.1/flash/text-to-speech](https://fal.ai/models/microsoft/mai-voice-2.1/flash/text-to-speech)

**Why it works**  
The encouraging style makes a product demo invitation feel direct without losing warmth.

<details>
<summary>Copy recipe</summary>

**Spoken text**

```text
Presenta tu producto con una voz que suena clara, cercana y lista para empezar. Entra, prueba la demo y comparte la idea.
```

**MAI inputs**

```json
{
  "text": "Presenta tu producto con una voz que suena clara, cercana y lista para empezar. Entra, prueba la demo y comparte la idea.",
  "voice": "es-ES-Marta",
  "style": "encouraging",
  "output_format": "mp3"
}
```

</details>


<a id="recipe-weekend-travel-ad"></a>
### Un week-end à vous

`flash` · `fr-FR-Soleil` · `excited` · `French` · `mp3`

[Spoken text file](data/prompts/weekend-travel-ad.txt) · **[Generate speech with Gemini 3.8 Flash TTS on Freebeat · Free credits at signup →][freebeat]** <!-- freebeat --> · Freebeat original recipe · Freebeat · Microsoft AI · [microsoft/mai-voice-2.1/flash/text-to-speech](https://fal.ai/models/microsoft/mai-voice-2.1/flash/text-to-speech)

**Why it works**  
The excited style gives a travel ad an easy lift across its two visual beats.

<details>
<summary>Copy recipe</summary>

**Spoken text**

```text
Ce week-end, laissez la ville derrière vous. Un train, une fenêtre ouverte, et le temps de regarder le paysage passer.
```

**MAI inputs**

```json
{
  "text": "Ce week-end, laissez la ville derrière vous. Un train, une fenêtre ouverte, et le temps de regarder le paysage passer.",
  "voice": "fr-FR-Soleil",
  "style": "excited",
  "output_format": "mp3"
}
```

</details>


<a id="podcast"></a>
## Podcasts

<a id="recipe-fal-welcome-plus"></a>
### Welcome Line on fal · MAI-Voice-2.1

`mai-voice-2.1` · `en-US-Harper` · `joyful` · `English` · `mp3`

[Spoken text file](data/prompts/fal-welcome-plus.txt) · **[Generate speech with Gemini 3.8 Flash TTS on Freebeat · Free credits at signup →][freebeat]** <!-- freebeat --> · Published example · fal · fal · [microsoft/mai-voice-2.1/text-to-speech](https://fal.ai/models/microsoft/mai-voice-2.1/text-to-speech)

**Why it works**  
Published fal input with the documented voice, style and output format lets readers compare the expressive variant.

<details>
<summary>Copy recipe</summary>

**Spoken text**

```text
Hello! This is MAI Voice from Microsoft, running on fal. It speaks with natural rhythm and rich emotion.
```

**MAI inputs**

```json
{
  "text": "Hello! This is MAI Voice from Microsoft, running on fal. It speaks with natural rhythm and rich emotion.",
  "voice": "en-US-Harper",
  "style": "joyful",
  "output_format": "mp3"
}
```

</details>


<a id="recipe-fal-welcome-flash"></a>
### Welcome Line on fal · Flash

`flash` · `en-US-Harper` · `joyful` · `English` · `mp3`

[Spoken text file](data/prompts/fal-welcome-flash.txt) · **[Generate speech with Gemini 3.8 Flash TTS on Freebeat · Free credits at signup →][freebeat]** <!-- freebeat --> · Published example · fal · fal · [microsoft/mai-voice-2.1/flash/text-to-speech](https://fal.ai/models/microsoft/mai-voice-2.1/flash/text-to-speech)

**Why it works**  
The same published line and settings make the low-latency Flash endpoint easy to compare with the expressive model.

<details>
<summary>Copy recipe</summary>

**Spoken text**

```text
Hello! This is MAI Voice from Microsoft, running on fal. It speaks with natural rhythm and rich emotion.
```

**MAI inputs**

```json
{
  "text": "Hello! This is MAI Voice from Microsoft, running on fal. It speaks with natural rhythm and rich emotion.",
  "voice": "en-US-Harper",
  "style": "joyful",
  "output_format": "mp3"
}
```

</details>


<a id="recipe-microsoft-natural-speech"></a>
### Text-to-speech made natural

`mai-voice-2.1` · `en-US-Harper` · `joyful` · `English` · `mp3`

[Spoken text file](data/prompts/microsoft-natural-speech.txt) · **[Generate speech with Gemini 3.8 Flash TTS on Freebeat · Free credits at signup →][freebeat]** <!-- freebeat --> · Published example · Microsoft AI · Microsoft AI · [MAI Voice 2 · Microsoft AI](https://microsoft.ai/models/mai-voice-2/)

**Why it works**  
This short published Microsoft line is a clean podcast ident and a useful sanity check for the default voice pairing.

<details>
<summary>Copy recipe</summary>

**Spoken text**

```text
Text-to-speech made natural.
```

**MAI inputs**

```json
{
  "text": "Text-to-speech made natural.",
  "voice": "en-US-Harper",
  "style": "joyful",
  "output_format": "mp3"
}
```

</details>


<a id="recipe-podcast-cold-open"></a>
### The Question Before the Story

`flash` · `de-DE-Mia` · `excited` · `English` · `mp3`

[Spoken text file](data/prompts/podcast-cold-open.txt) · **[Generate speech with Gemini 3.8 Flash TTS on Freebeat · Free credits at signup →][freebeat]** <!-- freebeat --> · Freebeat original recipe · Freebeat · Microsoft AI · [microsoft/mai-voice-2.1/flash/text-to-speech](https://fal.ai/models/microsoft/mai-voice-2.1/flash/text-to-speech)

**Why it works**  
A deliberate question at the top gives a podcast host a natural turn into the episode.

<details>
<summary>Copy recipe</summary>

**Spoken text**

```text
Before we begin, remember the question that brought you here: what changes when one ordinary choice becomes impossible to undo?
```

**MAI inputs**

```json
{
  "text": "Before we begin, remember the question that brought you here: what changes when one ordinary choice becomes impossible to undo?",
  "voice": "de-DE-Mia",
  "style": "excited",
  "output_format": "mp3"
}
```

</details>


<a id="character"></a>
## Characters & game roles

<a id="recipe-game-guardian"></a>
### The Guardian at the Gate

`flash` · `en-US-Ethan` · `determined` · `English` · `mp3`

[Spoken text file](data/prompts/game-guardian.txt) · **[Generate speech with Gemini 3.8 Flash TTS on Freebeat · Free credits at signup →][freebeat]** <!-- freebeat --> · Freebeat original recipe · Freebeat · Microsoft AI · [microsoft/mai-voice-2.1/flash/text-to-speech](https://fal.ai/models/microsoft/mai-voice-2.1/flash/text-to-speech)

**Why it works**  
The determined style gives a game character a firm objective with clear playable beats.

<details>
<summary>Copy recipe</summary>

**Spoken text**

```text
You have one chance to cross this bridge. Speak your name, show your courage, and do not look down.
```

**MAI inputs**

```json
{
  "text": "You have one chance to cross this bridge. Speak your name, show your courage, and do not look down.",
  "voice": "en-US-Ethan",
  "style": "determined",
  "output_format": "mp3"
}
```

</details>


<a id="recipe-comic-rival"></a>
### Rakibin Son Sözü

`flash` · `tr-TR-Aydin` · `serious` · `Turkish` · `mp3`

[Spoken text file](data/prompts/comic-rival.txt) · **[Generate speech with Gemini 3.8 Flash TTS on Freebeat · Free credits at signup →][freebeat]** <!-- freebeat --> · Freebeat original recipe · Freebeat · Microsoft AI · [microsoft/mai-voice-2.1/flash/text-to-speech](https://fal.ai/models/microsoft/mai-voice-2.1/flash/text-to-speech)

**Why it works**  
The Turkish rival line uses a serious style for a confident game confrontation.

<details>
<summary>Copy recipe</summary>

**Spoken text**

```text
Bu yarış burada bitmedi. Bir adım öndeyim, ama seni hafife alacak kadar aptal değilim.
```

**MAI inputs**

```json
{
  "text": "Bu yarış burada bitmedi. Bir adım öndeyim, ama seni hafife alacak kadar aptal değilim.",
  "voice": "tr-TR-Aydin",
  "style": "serious",
  "output_format": "mp3"
}
```

</details>


<a id="recipe-cozy-robot"></a>
### A Robot Learns Tea

`flash` · `de-DE-Klaus` · `confused` · `English` · `mp3`

[Spoken text file](data/prompts/cozy-robot.txt) · **[Generate speech with Gemini 3.8 Flash TTS on Freebeat · Free credits at signup →][freebeat]** <!-- freebeat --> · Freebeat original recipe · Freebeat · Microsoft AI · [microsoft/mai-voice-2.1/flash/text-to-speech](https://fal.ai/models/microsoft/mai-voice-2.1/flash/text-to-speech)

**Why it works**  
Short observations and a question let a character voice reveal curiosity through confusion.

<details>
<summary>Copy recipe</summary>

**Spoken text**

```text
Unidentified object: warm, fragrant, and held with two hands. Is this what humans call comfort?
```

**MAI inputs**

```json
{
  "text": "Unidentified object: warm, fragrant, and held with two hands. Is this what humans call comfort?",
  "voice": "de-DE-Klaus",
  "style": "confused",
  "output_format": "mp3"
}
```

</details>


<a id="recipe-fantasy-guide"></a>
### ผู้พิทักษ์แห่งป่า

`flash` · `th-TH-Krit` · `serious` · `Thai` · `mp3`

[Spoken text file](data/prompts/fantasy-guide.txt) · **[Generate speech with Gemini 3.8 Flash TTS on Freebeat · Free credits at signup →][freebeat]** <!-- freebeat --> · Freebeat original recipe · Freebeat · Microsoft AI · [microsoft/mai-voice-2.1/flash/text-to-speech](https://fal.ai/models/microsoft/mai-voice-2.1/flash/text-to-speech)

**Why it works**  
The Thai fantasy guide uses an adventurous world premise while keeping each instruction intelligible.

<details>
<summary>Copy recipe</summary>

**Spoken text**

```text
อย่าเดินตามแสงนั้น เข้าใกล้ต้นไม้ใหญ่แล้วฟังเสียงลม ป่าจะบอกทางกลับบ้านให้เจ้าเอง
```

**MAI inputs**

```json
{
  "text": "อย่าเดินตามแสงนั้น เข้าใกล้ต้นไม้ใหญ่แล้วฟังเสียงลม ป่าจะบอกทางกลับบ้านให้เจ้าเอง",
  "voice": "th-TH-Krit",
  "style": "serious",
  "output_format": "mp3"
}
```

</details>


<a id="dialect-multilingual"></a>
## Multilingual demos

<a id="recipe-mandarin-product-demo"></a>
### 三种语言，一个产品演示

`flash` · `zh-CN-Lan` · `happy` · `Chinese` · `mp3`

[Spoken text file](data/prompts/mandarin-product-demo.txt) · **[Generate speech with Gemini 3.8 Flash TTS on Freebeat · Free credits at signup →][freebeat]** <!-- freebeat --> · Freebeat original recipe · Freebeat · Microsoft AI · [microsoft/mai-voice-2.1/flash/text-to-speech](https://fal.ai/models/microsoft/mai-voice-2.1/flash/text-to-speech)

**Why it works**  
A language switch inside one demo tests how a locale-anchored voice handles a multilingual script.

<details>
<summary>Copy recipe</summary>

**Spoken text**

```text
现在我们用中文开始。Switch to English for the feature name, then finish with: gracias por mirar.
```

**MAI inputs**

```json
{
  "text": "现在我们用中文开始。Switch to English for the feature name, then finish with: gracias por mirar.",
  "voice": "zh-CN-Lan",
  "style": "happy",
  "output_format": "mp3"
}
```

</details>


<a id="recipe-korean-fashion-demo"></a>
### 오늘의 스타일을 만나보세요

`flash` · `ko-KR-Junho` · `excited` · `Korean` · `mp3`

[Spoken text file](data/prompts/korean-fashion-demo.txt) · **[Generate speech with Gemini 3.8 Flash TTS on Freebeat · Free credits at signup →][freebeat]** <!-- freebeat --> · Freebeat original recipe · Freebeat · Microsoft AI · [microsoft/mai-voice-2.1/flash/text-to-speech](https://fal.ai/models/microsoft/mai-voice-2.1/flash/text-to-speech)

**Why it works**  
The Korean product line pairs an energetic style with two concise calls to action.

<details>
<summary>Copy recipe</summary>

**Spoken text**

```text
오늘의 스타일을 만나보세요. 한 번의 터치로 새로운 룩을 만들고, 마음에 들면 바로 공유하세요.
```

**MAI inputs**

```json
{
  "text": "오늘의 스타일을 만나보세요. 한 번의 터치로 새로운 룩을 만들고, 마음에 들면 바로 공유하세요.",
  "voice": "ko-KR-Junho",
  "style": "excited",
  "output_format": "mp3"
}
```

</details>


<a id="recipe-hindi-app-launch"></a>
### आपका नया सफ़र शुरू

`flash` · `hi-IN-Kavya` · `excited` · `Hindi` · `mp3`

[Spoken text file](data/prompts/hindi-app-launch.txt) · **[Generate speech with Gemini 3.8 Flash TTS on Freebeat · Free credits at signup →][freebeat]** <!-- freebeat --> · Freebeat original recipe · Freebeat · Microsoft AI · [microsoft/mai-voice-2.1/flash/text-to-speech](https://fal.ai/models/microsoft/mai-voice-2.1/flash/text-to-speech)

**Why it works**  
The Hindi launch copy stays in its own language and uses a clear, upbeat style for a mobile demo.

<details>
<summary>Copy recipe</summary>

**Spoken text**

```text
आपका नया सफ़र आज से शुरू होता है। ऐप खोलिए, अपनी पसंद चुनिए और हर कदम को अपनी कहानी बनाइए।
```

**MAI inputs**

```json
{
  "text": "आपका नया सफ़र आज से शुरू होता है। ऐप खोलिए, अपनी पसंद चुनिए और हर कदम को अपनी कहानी बनाइए।",
  "voice": "hi-IN-Kavya",
  "style": "excited",
  "output_format": "mp3"
}
```

</details>


<a id="recipe-spanish-travel-teaser"></a>
### Tu próximo destino

`flash` · `es-MX-Valeria` · `joyful` · `Spanish` · `mp3`

[Spoken text file](data/prompts/spanish-travel-teaser.txt) · **[Generate speech with Gemini 3.8 Flash TTS on Freebeat · Free credits at signup →][freebeat]** <!-- freebeat --> · Freebeat original recipe · Freebeat · Microsoft AI · [microsoft/mai-voice-2.1/flash/text-to-speech](https://fal.ai/models/microsoft/mai-voice-2.1/flash/text-to-speech)

**Why it works**  
The joyful Spanish teaser gives each imperative a distinct beat for social edits.

<details>
<summary>Copy recipe</summary>

**Spoken text**

```text
Tu próximo destino está más cerca de lo que imaginas. Abre el mapa, elige la ruta y empieza la aventura.
```

**MAI inputs**

```json
{
  "text": "Tu próximo destino está más cerca de lo que imaginas. Abre el mapa, elige la ruta y empieza la aventura.",
  "voice": "es-MX-Valeria",
  "style": "joyful",
  "output_format": "mp3"
}
```

</details>


<a id="customer-service"></a>
## Customer service

<a id="recipe-customer-apology"></a>
### We Have Your Order

`flash` · `en-GB-Emily` · `sad` · `English` · `mp3`

[Spoken text file](data/prompts/customer-apology.txt) · **[Generate speech with Gemini 3.8 Flash TTS on Freebeat · Free credits at signup →][freebeat]** <!-- freebeat --> · Freebeat original recipe · Freebeat · Microsoft AI · [microsoft/mai-voice-2.1/flash/text-to-speech](https://fal.ai/models/microsoft/mai-voice-2.1/flash/text-to-speech)

**Why it works**  
The sad style acknowledges the problem before moving into a concrete support promise.

<details>
<summary>Copy recipe</summary>

**Spoken text**

```text
I found your order and I can see what happened. I am sorry for the delay, and I will stay with you while we fix it.
```

**MAI inputs**

```json
{
  "text": "I found your order and I can see what happened. I am sorry for the delay, and I will stay with you while we fix it.",
  "voice": "en-GB-Emily",
  "style": "sad",
  "output_format": "mp3"
}
```

</details>


<a id="recipe-french-concierge"></a>
### Votre réservation est confirmée

`flash` · `fr-FR-Harper` · `customer_call_center` · `French` · `mp3`

[Spoken text file](data/prompts/french-concierge.txt) · **[Generate speech with Gemini 3.8 Flash TTS on Freebeat · Free credits at signup →][freebeat]** <!-- freebeat --> · Freebeat original recipe · Freebeat · Microsoft AI · [microsoft/mai-voice-2.1/flash/text-to-speech](https://fal.ai/models/microsoft/mai-voice-2.1/flash/text-to-speech)

**Why it works**  
The customer-call-center style keeps a French service update precise and calm.

<details>
<summary>Copy recipe</summary>

**Spoken text**

```text
Bonjour, votre réservation est confirmée pour demain à dix-neuf heures. Si vous avez une question, nous sommes là pour vous aider.
```

**MAI inputs**

```json
{
  "text": "Bonjour, votre réservation est confirmée pour demain à dix-neuf heures. Si vous avez une question, nous sommes là pour vous aider.",
  "voice": "fr-FR-Harper",
  "style": "customer_call_center",
  "output_format": "mp3"
}
```

</details>


<a id="recipe-german-order-update"></a>
### Ihre Bestellung ist unterwegs

`flash` · `de-DE-Grant` · `customer_call_center` · `German` · `mp3`

[Spoken text file](data/prompts/german-order-update.txt) · **[Generate speech with Gemini 3.8 Flash TTS on Freebeat · Free credits at signup →][freebeat]** <!-- freebeat --> · Freebeat original recipe · Freebeat · Microsoft AI · [microsoft/mai-voice-2.1/flash/text-to-speech](https://fal.ai/models/microsoft/mai-voice-2.1/flash/text-to-speech)

**Why it works**  
A neutral German service update benefits from the dedicated customer-call-center style.

<details>
<summary>Copy recipe</summary>

**Spoken text**

```text
Gute Nachrichten: Ihre Bestellung ist unterwegs und kommt voraussichtlich morgen an. Vielen Dank für Ihre Geduld.
```

**MAI inputs**

```json
{
  "text": "Gute Nachrichten: Ihre Bestellung ist unterwegs und kommt voraussichtlich morgen an. Vielen Dank für Ihre Geduld.",
  "voice": "de-DE-Grant",
  "style": "customer_call_center",
  "output_format": "mp3"
}
```

</details>


<a id="recipe-turkish-support"></a>
### Siparişiniz için buradayız

`flash` · `tr-TR-Harper` · `customer_call_center` · `Turkish` · `mp3`

[Spoken text file](data/prompts/turkish-support.txt) · **[Generate speech with Gemini 3.8 Flash TTS on Freebeat · Free credits at signup →][freebeat]** <!-- freebeat --> · Freebeat original recipe · Freebeat · Microsoft AI · [microsoft/mai-voice-2.1/flash/text-to-speech](https://fal.ai/models/microsoft/mai-voice-2.1/flash/text-to-speech)

**Why it works**  
The Turkish support message moves from reassurance to action in two clear sentences.

<details>
<summary>Copy recipe</summary>

**Spoken text**

```text
Siparişinizle ilgili her şeyi kontrol ettim. Bir sonraki adımı şimdi birlikte tamamlayabiliriz.
```

**MAI inputs**

```json
{
  "text": "Siparişinizle ilgili her şeyi kontrol ettim. Bir sonraki adımı şimdi birlikte tamamlayabiliriz.",
  "voice": "tr-TR-Harper",
  "style": "customer_call_center",
  "output_format": "mp3"
}
```

</details>


<a id="education"></a>
## Education & explainers

<a id="recipe-audiobook-chapter"></a>
### Chapter One · The River

`flash` · `en-US-Sage` · `educational` · `English` · `mp3`

[Spoken text file](data/prompts/audiobook-chapter.txt) · **[Generate speech with Gemini 3.8 Flash TTS on Freebeat · Free credits at signup →][freebeat]** <!-- freebeat --> · Freebeat original recipe · Freebeat · Microsoft AI · [microsoft/mai-voice-2.1/flash/text-to-speech](https://fal.ai/models/microsoft/mai-voice-2.1/flash/text-to-speech)

**Why it works**  
The educational style gives a textbook-like explanation a steady, listenable rhythm.

<details>
<summary>Copy recipe</summary>

**Spoken text**

```text
A river remembers every season through the stones it moves. To study its path, begin where the water first touches the valley.
```

**MAI inputs**

```json
{
  "text": "A river remembers every season through the stones it moves. To study its path, begin where the water first touches the valley.",
  "voice": "en-US-Sage",
  "style": "educational",
  "output_format": "mp3"
}
```

</details>


<a id="recipe-portuguese-lesson"></a>
### Uma aula sobre som

`flash` · `pt-BR-Grant` · `educational` · `Portuguese` · `mp3`

[Spoken text file](data/prompts/portuguese-lesson.txt) · **[Generate speech with Gemini 3.8 Flash TTS on Freebeat · Free credits at signup →][freebeat]** <!-- freebeat --> · Freebeat original recipe · Freebeat · Microsoft AI · [microsoft/mai-voice-2.1/flash/text-to-speech](https://fal.ai/models/microsoft/mai-voice-2.1/flash/text-to-speech)

**Why it works**  
The Portuguese science paragraph is compact enough for a lesson card and uses a documented educational style.

<details>
<summary>Copy recipe</summary>

**Spoken text**

```text
O som viaja em ondas. Quando a vibração encontra o ouvido, o cérebro transforma esse movimento em uma experiência que podemos reconhecer.
```

**MAI inputs**

```json
{
  "text": "O som viaja em ondas. Quando a vibração encontra o ouvido, o cérebro transforma esse movimento em uma experiência que podemos reconhecer.",
  "voice": "pt-BR-Grant",
  "style": "educational",
  "output_format": "mp3"
}
```

</details>


<a id="recipe-thai-museum-guide"></a>
### เสียงจากอดีต

`flash` · `th-TH-Grant` · `educational` · `Thai` · `mp3`

[Spoken text file](data/prompts/thai-museum-guide.txt) · **[Generate speech with Gemini 3.8 Flash TTS on Freebeat · Free credits at signup →][freebeat]** <!-- freebeat --> · Freebeat original recipe · Freebeat · Microsoft AI · [microsoft/mai-voice-2.1/flash/text-to-speech](https://fal.ai/models/microsoft/mai-voice-2.1/flash/text-to-speech)

**Why it works**  
A Thai museum guide line gives learners a concrete object and a clear explanatory arc.

<details>
<summary>Copy recipe</summary>

**Spoken text**

```text
วัตถุชิ้นนี้มีอายุมากกว่าร้อยปี ลวดลายบนพื้นผิวบอกเล่าเรื่องราวของผู้คนที่เคยใช้ชีวิตอยู่ที่นี่
```

**MAI inputs**

```json
{
  "text": "วัตถุชิ้นนี้มีอายุมากกว่าร้อยปี ลวดลายบนพื้นผิวบอกเล่าเรื่องราวของผู้คนที่เคยใช้ชีวิตอยู่ที่นี่",
  "voice": "th-TH-Grant",
  "style": "educational",
  "output_format": "mp3"
}
```

</details>


<a id="recipe-chinese-science"></a>
### 潮汐是怎么发生的

`flash` · `zh-CN-Grant` · `educational` · `Chinese` · `mp3`

[Spoken text file](data/prompts/chinese-science.txt) · **[Generate speech with Gemini 3.8 Flash TTS on Freebeat · Free credits at signup →][freebeat]** <!-- freebeat --> · Freebeat original recipe · Freebeat · Microsoft AI · [microsoft/mai-voice-2.1/flash/text-to-speech](https://fal.ai/models/microsoft/mai-voice-2.1/flash/text-to-speech)

**Why it works**  
The Mandarin explanation uses two connected sentences to make a science concept easy to follow.

<details>
<summary>Copy recipe</summary>

**Spoken text**

```text
月球的引力会拉动海水，地球自转又让海面产生周期性的变化。我们看到的涨潮和退潮，就是这场运动留下的节奏。
```

**MAI inputs**

```json
{
  "text": "月球的引力会拉动海水，地球自转又让海面产生周期性的变化。我们看到的涨潮和退潮，就是这场运动留下的节奏。",
  "voice": "zh-CN-Grant",
  "style": "educational",
  "output_format": "mp3"
}
```

</details>


<a id="social-video"></a>
## Social video voiceovers

<a id="recipe-music-video-voiceover"></a>
### Behind the Chorus

`flash` · `en-AU-Isla` · `whispering` · `English` · `mp3`

[Spoken text file](data/prompts/music-video-voiceover.txt) · **[Generate speech with Gemini 3.8 Flash TTS on Freebeat · Free credits at signup →][freebeat]** <!-- freebeat --> · Freebeat original recipe · Freebeat · Microsoft AI · [microsoft/mai-voice-2.1/flash/text-to-speech](https://fal.ai/models/microsoft/mai-voice-2.1/flash/text-to-speech)

**Why it works**  
A whispering voice-over leaves room for the music and creates an intimate behind-the-scenes reel.

<details>
<summary>Copy recipe</summary>

**Spoken text**

```text
The chorus was written at 2 a.m., when the room was quiet and the melody finally told the truth.
```

**MAI inputs**

```json
{
  "text": "The chorus was written at 2 a.m., when the room was quiet and the melody finally told the truth.",
  "voice": "en-AU-Isla",
  "style": "whispering",
  "output_format": "mp3"
}
```

</details>


<a id="recipe-game-trailer-hype"></a>
### Enter the Arena

`flash` · `en-US-Ethan` · `shouting` · `English` · `mp3`

[Spoken text file](data/prompts/game-trailer-hype.txt) · **[Generate speech with Gemini 3.8 Flash TTS on Freebeat · Free credits at signup →][freebeat]** <!-- freebeat --> · Freebeat original recipe · Freebeat · Microsoft AI · [microsoft/mai-voice-2.1/flash/text-to-speech](https://fal.ai/models/microsoft/mai-voice-2.1/flash/text-to-speech)

**Why it works**  
Short exclamations give a game trailer clean edit points and a high-energy finish.

<details>
<summary>Copy recipe</summary>

**Spoken text**

```text
The doors are open! The crowd is ready! Step into the arena and make your move!
```

**MAI inputs**

```json
{
  "text": "The doors are open! The crowd is ready! Step into the arena and make your move!",
  "voice": "en-US-Ethan",
  "style": "shouting",
  "output_format": "mp3"
}
```

</details>


<a id="recipe-korean-asmr"></a>
### 조용한 밤의 소리

`flash` · `ko-KR-Haena` · `softvoice` · `Korean` · `mp3`

[Spoken text file](data/prompts/korean-asmr.txt) · **[Generate speech with Gemini 3.8 Flash TTS on Freebeat · Free credits at signup →][freebeat]** <!-- freebeat --> · Freebeat original recipe · Freebeat · Microsoft AI · [microsoft/mai-voice-2.1/flash/text-to-speech](https://fal.ai/models/microsoft/mai-voice-2.1/flash/text-to-speech)

**Why it works**  
The softvoice style keeps the Korean ASMR script close and calm for a short vertical video.

<details>
<summary>Copy recipe</summary>

**Spoken text**

```text
이제 천천히 숨을 쉬어 보세요. 빗소리를 들으며 오늘의 긴장을 조금씩 내려놓습니다.
```

**MAI inputs**

```json
{
  "text": "이제 천천히 숨을 쉬어 보세요. 빗소리를 들으며 오늘의 긴장을 조금씩 내려놓습니다.",
  "voice": "ko-KR-Haena",
  "style": "softvoice",
  "output_format": "mp3"
}
```

</details>


<a id="recipe-hindi-reel"></a>
### एक मिनट अपने लिए

`flash` · `hi-IN-Priya` · `happy` · `Hindi` · `mp3`

[Spoken text file](data/prompts/hindi-reel.txt) · **[Generate speech with Gemini 3.8 Flash TTS on Freebeat · Free credits at signup →][freebeat]** <!-- freebeat --> · Freebeat original recipe · Freebeat · Microsoft AI · [microsoft/mai-voice-2.1/flash/text-to-speech](https://fal.ai/models/microsoft/mai-voice-2.1/flash/text-to-speech)

**Why it works**  
The Hindi reel copy opens with a simple invitation and ends on a bright emotional cue.

<details>
<summary>Copy recipe</summary>

**Spoken text**

```text
एक मिनट अपने लिए निकालिए। संगीत चलाइए, आँखें बंद कीजिए और इस पल को महसूस कीजिए।
```

**MAI inputs**

```json
{
  "text": "एक मिनट अपने लिए निकालिए। संगीत चलाइए, आँखें बंद कीजिए और इस पल को महसूस कीजिए।",
  "voice": "hi-IN-Priya",
  "style": "happy",
  "output_format": "mp3"
}
```

</details>


<a id="emotion-control"></a>
## Emotion control

<a id="recipe-shouting-hype"></a>
### The Final Beat

`flash` · `en-US-Olivia` · `shouting` · `English` · `mp3`

[Spoken text file](data/prompts/shouting-hype.txt) · **[Generate speech with Gemini 3.8 Flash TTS on Freebeat · Free credits at signup →][freebeat]** <!-- freebeat --> · Freebeat original recipe · Freebeat · Microsoft AI · [microsoft/mai-voice-2.1/flash/text-to-speech](https://fal.ai/models/microsoft/mai-voice-2.1/flash/text-to-speech)

**Why it works**  
The shouting style turns a short line into a ready-to-cut concert or creator-event peak.

<details>
<summary>Copy recipe</summary>

**Spoken text**

```text
This is the final beat! Hands up, voices loud, and let the whole room move together!
```

**MAI inputs**

```json
{
  "text": "This is the final beat! Hands up, voices loud, and let the whole room move together!",
  "voice": "en-US-Olivia",
  "style": "shouting",
  "output_format": "mp3"
}
```

</details>


<a id="recipe-whisper-asmr"></a>
### The Sound Beneath the Rain

`flash` · `de-DE-Mia` · `whispering` · `English` · `mp3`

[Spoken text file](data/prompts/whisper-asmr.txt) · **[Generate speech with Gemini 3.8 Flash TTS on Freebeat · Free credits at signup →][freebeat]** <!-- freebeat --> · Freebeat original recipe · Freebeat · Microsoft AI · [microsoft/mai-voice-2.1/flash/text-to-speech](https://fal.ai/models/microsoft/mai-voice-2.1/flash/text-to-speech)

**Why it works**  
The whispering style makes the two-level sound image work for an ASMR opening.

<details>
<summary>Copy recipe</summary>

**Spoken text**

```text
Listen closely. Beneath the rain, there is a second rhythm, softer than a heartbeat.
```

**MAI inputs**

```json
{
  "text": "Listen closely. Beneath the rain, there is a second rhythm, softer than a heartbeat.",
  "voice": "de-DE-Mia",
  "style": "whispering",
  "output_format": "mp3"
}
```

</details>


<a id="recipe-french-heartfelt"></a>
### La dernière lumière

`flash` · `fr-FR-Soleil` · `sad` · `French` · `mp3`

[Spoken text file](data/prompts/french-heartfelt.txt) · **[Generate speech with Gemini 3.8 Flash TTS on Freebeat · Free credits at signup →][freebeat]** <!-- freebeat --> · Freebeat original recipe · Freebeat · Microsoft AI · [microsoft/mai-voice-2.1/flash/text-to-speech](https://fal.ai/models/microsoft/mai-voice-2.1/flash/text-to-speech)

**Why it works**  
A sad French delivery gives the single image a clear emotional contour without extra direction controls.

<details>
<summary>Copy recipe</summary>

**Spoken text**

```text
Je garde cette dernière lumière allumée, juste assez longtemps pour retrouver le chemin de la maison.
```

**MAI inputs**

```json
{
  "text": "Je garde cette dernière lumière allumée, juste assez longtemps pour retrouver le chemin de la maison.",
  "voice": "fr-FR-Soleil",
  "style": "sad",
  "output_format": "mp3"
}
```

</details>


<a id="recipe-thai-celebration"></a>
### คืนนี้เราฉลองกัน

`flash` · `th-TH-Nattapong` · `excited` · `Thai` · `mp3`

[Spoken text file](data/prompts/thai-celebration.txt) · **[Generate speech with Gemini 3.8 Flash TTS on Freebeat · Free credits at signup →][freebeat]** <!-- freebeat --> · Freebeat original recipe · Freebeat · Microsoft AI · [microsoft/mai-voice-2.1/flash/text-to-speech](https://fal.ai/models/microsoft/mai-voice-2.1/flash/text-to-speech)

**Why it works**  
The excited Thai line is built for a celebratory music-video cut with a natural final lift.

<details>
<summary>Copy recipe</summary>

**Spoken text**

```text
คืนนี้เราฉลองกันให้เต็มที่ เพลงดังขึ้นอีกนิด แล้วเต้นไปพร้อมกันจนกว่าจะเช้า
```

**MAI inputs**

```json
{
  "text": "คืนนี้เราฉลองกันให้เต็มที่ เพลงดังขึ้นอีกนิด แล้วเต้นไปพร้อมกันจนกว่าจะเช้า",
  "voice": "th-TH-Nattapong",
  "style": "excited",
  "output_format": "mp3"
}
```

</details>


<a id="voice-style-reference"></a>
## Voice and style reference

Every voice ID and its available style values are copied from the supplied Microsoft voice table. Choose only a style listed on the same row.

| Voice ID | Styles |
| --- | --- |
| `cs-CZ-Grant` | agent, audiobook, customer_call_center, educational, narrator, neutral |
| `cs-CZ-Harper` | agent, audiobook, customer_call_center, educational, narrator, neutral |
| `da-DK-Grant` | agent, customer_call_center, educational, narrator, neutral |
| `da-DK-Harper` | agent, audiobook, customer_call_center, educational, narrator, neutral |
| `de-DE-Grant` | agent, audiobook, customer_call_center, educational, narrator, neutral |
| `de-DE-Harper` | agent, audiobook, customer_call_center, educational, narrator, neutral |
| `de-DE-Klaus` | angry, confused, determined, disgusted, embarrassed, excited, fearful, happy, hopeful, jealous, joyful, neutral, regretful, relieved, sad, shouting, softvoice, surprised, whispering |
| `de-DE-Mia` | angry, confused, determined, disgusted, embarrassed, excited, fearful, happy, hopeful, jealous, joyful, neutral, regretful, relieved, sad, shouting, softvoice, surprised, whispering |
| `en-AU-Isla` | angry, confused, determined, disgusted, embarrassed, excited, fearful, happy, hopeful, jealous, joyful, neutral, regretful, relieved, sad, shouting, softvoice, surprised, whispering |
| `en-GB-Emily` | agent, angry, audiobook, confused, customer_call_center, disgusted, educational, embarrassed, excited, fearful, happy, jealous, joyful, narrator, neutral, sad, surprised |
| `en-GB-Harry` | agent, angry, audiobook, customer_call_center, disgusted, educational, fearful, joyful, narrator, neutral, sad, surprised |
| `en-IN-Dhruv` | neutral |
| `en-IN-Priya` | neutral |
| `en-US-Ethan` | angry, confused, determined, disgusted, embarrassed, excited, fearful, happy, hopeful, jealous, joyful, neutral, regretful, relieved, sad, shouting, softvoice, surprised, whispering |
| `en-US-Grant` | agent, audiobook, customer_call_center, educational, narrator, neutral |
| `en-US-Harper` | agent, angry, audiobook, confused, customer_call_center, determined, educational, embarrassed, excited, happy, hopeful, joyful, narrator, neutral, regretful, relieved, sad, shouting, softvoice, whispering |
| `en-US-Iris` | neutral |
| `en-US-Jasper` | neutral |
| `en-US-Olivia` | angry, confused, determined, disgusted, embarrassed, excited, fearful, happy, hopeful, jealous, joyful, neutral, regretful, relieved, sad, shouting, softvoice, surprised, whispering |
| `en-US-Sage` | agent, audiobook, customer_call_center, educational, narrator, neutral |
| `es-ES-Marta` | adventurous, caringempathy, curious, encouraging, excited, friendlycheerful, neutral, nostalgic, reflective, saddisappointed, serious |
| `es-MX-Alejo` | angry, confused, determined, disgusted, embarrassed, excited, fearful, happy, hopeful, jealous, joyful, neutral, regretful, relieved, sad, shouting, softvoice, surprised, whispering |
| `es-MX-Grant` | neutral |
| `es-MX-Harper` | agent, audiobook, customer_call_center, educational, narrator, neutral |
| `es-MX-Valeria` | angry, confused, determined, disgusted, embarrassed, excited, fearful, happy, hopeful, jealous, joyful, neutral, regretful, relieved, sad, shouting, softvoice, surprised, whispering |
| `fi-FI-Grant` | neutral |
| `fi-FI-Harper` | agent, audiobook, customer_call_center, educational, narrator, neutral |
| `fr-FR-Grant` | neutral |
| `fr-FR-Harper` | agent, audiobook, customer_call_center, educational, narrator, neutral |
| `fr-FR-Marc` | angry, confused, determined, disgusted, embarrassed, excited, fearful, happy, hopeful, jealous, joyful, neutral, regretful, relieved, sad, shouting, softvoice, surprised, whispering |
| `fr-FR-Soleil` | angry, confused, determined, disgusted, embarrassed, excited, fearful, happy, hopeful, jealous, joyful, neutral, regretful, relieved, sad, shouting, softvoice, surprised, whispering |
| `hi-IN-Arjun` | angry, confused, disgusted, embarrassed, excited, fearful, happy, hopeful, jealous, joyful, neutral, regretful, sad, surprised |
| `hi-IN-Dhruv` | angry, confused, determined, disgusted, embarrassed, excited, fearful, happy, hopeful, jealous, joyful, neutral, regretful, relieved, sad, shouting, softvoice, surprised, whispering |
| `hi-IN-Grant` | audiobook, neutral |
| `hi-IN-Harper` | agent, customer_call_center, educational, narrator, neutral |
| `hi-IN-Kavya` | angry, confused, determined, disgusted, embarrassed, excited, fearful, happy, hopeful, jealous, joyful, neutral, regretful, relieved, sad, shouting, softvoice, surprised, whispering |
| `hi-IN-Priya` | angry, confused, determined, disgusted, embarrassed, excited, fearful, happy, hopeful, jealous, joyful, neutral, regretful, relieved, sad, shouting, softvoice, surprised, whispering |
| `hu-HU-Bence` | neutral |
| `hu-HU-Grant` | neutral |
| `hu-HU-Harper` | agent, audiobook, customer_call_center, educational, narrator, neutral |
| `hu-HU-Levente` | neutral |
| `hu-HU-Lilla` | neutral |
| `hu-HU-Reka` | neutral |
| `id-ID-Grant` | agent, audiobook, customer_call_center, educational, narrator, neutral |
| `id-ID-Harper` | neutral |
| `it-IT-Grant` | audiobook, educational, neutral |
| `it-IT-Harper` | agent, customer_call_center, narrator, neutral |
| `it-IT-Luca` | angry, confused, determined, disgusted, embarrassed, excited, fearful, happy, hopeful, jealous, joyful, neutral, regretful, relieved, sad, shouting, softvoice, surprised, whispering |
| `it-IT-Rosa` | angry, confused, determined, disgusted, embarrassed, excited, fearful, happy, hopeful, jealous, joyful, neutral, regretful, relieved, sad, shouting, softvoice, surprised, whispering |
| `ko-KR-Grant` | agent, audiobook, customer_call_center, educational, narrator, neutral |
| `ko-KR-Haena` | angry, confused, determined, embarrassed, excited, happy, hopeful, joyful, neutral, regretful, relieved, sad, softvoice, surprised |
| `ko-KR-Harper` | agent, audiobook, customer_call_center, educational, narrator, neutral |
| `ko-KR-Junho` | angry, confused, determined, embarrassed, excited, happy, hopeful, joyful, neutral, relieved, sad, softvoice |
| `nb-NO-Grant` | educational, neutral |
| `nb-NO-Harper` | agent, audiobook, customer_call_center, narrator, neutral |
| `nl-NL-Grant` | agent, customer_call_center, educational, narrator, neutral |
| `nl-NL-Harper` | agent, audiobook, customer_call_center, educational, narrator, neutral |
| `nl-NL-Sander` | adventurous, caringempathy, curious, encouraging, excited, friendlycheerful, neutral, nostalgic, reflective, saddisappointed, serious |
| `pl-PL-Grant` | neutral |
| `pl-PL-Harper` | agent, audiobook, customer_call_center, educational, narrator, neutral |
| `pt-BR-Caio` | angry, confused, determined, disgusted, embarrassed, excited, fearful, happy, hopeful, jealous, joyful, neutral, regretful, relieved, sad, shouting, softvoice, surprised, whispering |
| `pt-BR-Grant` | agent, customer_call_center, educational, neutral |
| `pt-BR-Harper` | audiobook, narrator, neutral |
| `pt-BR-Luana` | angry, confused, determined, disgusted, embarrassed, excited, fearful, happy, hopeful, jealous, joyful, neutral, regretful, relieved, sad, shouting, softvoice, surprised, whispering |
| `pt-BR-Pedro` | confused, determined, embarrassed, excited, happy, hopeful, joyful, neutral, regretful, relieved, sad, softvoice, surprised |
| `pt-BR-Rafael` | angry, confused, determined, embarrassed, excited, happy, hopeful, joyful, neutral, regretful, relieved, sad, softvoice, surprised |
| `pt-PT-Grant` | neutral |
| `pt-PT-Harper` | neutral |
| `pt-PT-Rui` | angry, confused, determined, embarrassed, excited, happy, hopeful, joyful, neutral, regretful, relieved, sad, softvoice, surprised |
| `ro-RO-Andrei` | neutral |
| `ro-RO-Elena` | neutral |
| `ro-RO-Grant` | agent, customer_call_center, educational, narrator, neutral |
| `ro-RO-Harper` | audiobook, neutral |
| `ro-RO-Ioana` | neutral |
| `ro-RO-Radu` | neutral |
| `ru-RU-Grant` | agent, customer_call_center, neutral |
| `ru-RU-Harper` | audiobook, educational, narrator, neutral |
| `ru-RU-Lev` | adventurous, caringempathy, curious, encouraging, excited, friendlycheerful, neutral, nostalgic, reflective, saddisappointed, serious |
| `ru-RU-Masha` | adventurous, caringempathy, curious, encouraging, excited, friendlycheerful, neutral, nostalgic, reflective, saddisappointed, serious |
| `sv-SE-Grant` | neutral |
| `sv-SE-Harper` | agent, audiobook, customer_call_center, educational, narrator, neutral |
| `th-TH-Grant` | agent, audiobook, customer_call_center, educational, narrator, neutral |
| `th-TH-Harper` | agent, audiobook, customer_call_center, educational, narrator, neutral |
| `th-TH-Krit` | adventurous, caringempathy, curious, encouraging, excited, friendlycheerful, neutral, nostalgic, reflective, saddisappointed, serious |
| `th-TH-Nattapong` | adventurous, caringempathy, curious, encouraging, excited, friendlycheerful, neutral, nostalgic, reflective, saddisappointed, serious |
| `tr-TR-Aydin` | adventurous, caringempathy, curious, encouraging, excited, friendlycheerful, neutral, nostalgic, reflective, saddisappointed, serious |
| `tr-TR-Elif` | adventurous, caringempathy, curious, encouraging, excited, friendlycheerful, neutral, nostalgic, reflective, saddisappointed, serious |
| `tr-TR-Grant` | educational, narrator, neutral |
| `tr-TR-Harper` | agent, audiobook, customer_call_center, neutral |
| `vi-VN-Grant` | agent, customer_call_center, educational, narrator, neutral |
| `vi-VN-Harper` | audiobook, neutral |
| `zh-CN-Bo` | angry, confused, determined, disgusted, embarrassed, excited, fearful, happy, hopeful, jealous, joyful, neutral, regretful, relieved, sad, shouting, softvoice, surprised, whispering |
| `zh-CN-Grant` | agent, audiobook, customer_call_center, educational, narrator, neutral |
| `zh-CN-Harper` | agent, audiobook, customer_call_center, educational, narrator, neutral |
| `zh-CN-Lan` | angry, confused, disgusted, embarrassed, excited, fearful, happy, joyful, neutral, sad, surprised |
| `zh-CN-Mei` | angry, confused, determined, disgusted, embarrassed, excited, fearful, happy, hopeful, jealous, joyful, neutral, regretful, relieved, sad, shouting, softvoice, surprised, whispering |
| `zh-CN-Wei` | angry, confused, disgusted, embarrassed, excited, fearful, happy, hopeful, jealous, joyful, neutral, regretful, sad, surprised |

## Sources

- [Microsoft Learn: MAI voices](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/mai-voices)
- [fal: MAI-Voice-2.1](https://fal.ai/models/microsoft/mai-voice-2.1/text-to-speech)
- [Microsoft AI: MAI Voice 2](https://microsoft.ai/models/mai-voice-2/)
- [Microsoft Tech Community announcement](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/build-expressive-voice-experiences-with-new-mai-models-in-microsoft-foundry/4524637)

## Install as a skill

[Install as a skill](SKILL.md) · [JSON catalog](data/prompts.json)

Use these recipes in Claude Code or Codex, or generate speech now with **[Gemini 3.8 Flash TTS on Freebeat · Free credits at signup →][freebeat]**. MAI-Voice-2.1 is coming to Freebeat next.

[freebeat]: https://freebeat.ai/music-generator?model=gemini-3.8-flash-tts&utm_source=github&utm_medium=awesome&utm_campaign=mai-voice-2-1
