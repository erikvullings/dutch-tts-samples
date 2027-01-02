# Dutch TTS samples

Listen to and compare open text-to-speech (TTS) models speaking **Dutch** (and some English),
generated primarily locally on an Apple Silicon Mac, with explicitly labelled hosted exceptions. Few Dutch samples are published for most TTS
models, so this repository collects one fixed set of prompts rendered by several engines,
plus the scripts to reproduce them on your own machine.

> **All audio in this repository is AI-generated.** The cloning references are synthetic,
> but some preset embeddings are derived from recordings of real speakers (see
> [Licences](#licences-and-attribution) and [Voice cloning and consent](#voice-cloning-and-consent)).

The samples come from an evaluation of local Dutch speech for a voice assistant. They are a
listening aid, not a benchmark.

**[▶ Listen to all samples in your browser](https://erikvullings.github.io/dutch-tts-samples/)**:
a player page with every engine side by side. Each sample folder also has a README that links
to its section of the player page.

## No performance numbers

**This repository deliberately publishes no timing, real-time-factor or memory figures.** Other
workloads shared the GPU during the original trials, so the numbers were not reliable. The
benchmarking scripts measure first-audio delay, real-time factor and peak memory, and write
them to `output/<name>-results.json`, so you can benchmark on your own hardware. Only qualitative
observations are given below (for example, whether an engine streams).

## Prompts

Every engine uses the same prompts (`scripts/common.py`):

| Name | Text |
| --- | --- |
| `nl-short` | Goedemorgen, uw afspraak is morgen om half tien. |
| `nl-long` | Goedemorgen, ik heb uw afspraak voor donderdag om half tien bevestigd. Het adres is Stationsstraat 24 in Utrecht. Laat het gerust weten als u liever een ander tijdstip kiest; dan bekijken we samen de mogelijkheden. |
| `nl-long-normalized` | Same as `nl-long`, with "24" written out as "vierentwintig". |
| `en-short` | Good morning, your appointment is tomorrow at nine thirty. |
| `en-long` | Good morning, I have confirmed your appointment for Thursday at nine thirty. The address is 24 Station Street in Utrecht. Please let me know if another time would suit you better, and we can look at the available options together. |

## Samples

| Folder | Engine | Voice or cloning reference | Streams? |
| --- | --- | --- | --- |
| [`samples/piper`](samples/piper) | [Piper](https://github.com/OHF-Voice/piper1-gpl) | `piper-*`: nl_NL Ronnie (male), en_US Kristin (female). `piper-female-*`: nl_NL MLS speaker 12500 (id 10), en_US LJ Speech | Yes |
| [`samples/piper/nl_NL-mls-medium-speakers`](samples/piper/nl_NL-mls-medium-speakers) | Piper `nl_NL-mls-medium` | All 52 speakers saying `nl-short` (`mls-<id>-<MLS speaker>.wav`) | Yes |
| [`samples/pocket`](samples/pocket) | [Pocket TTS](https://huggingface.co/kyutai/pocket-tts): pockettts.cpp Q8 on Metal and official non-cloning model on CPU | Synthetic references; official Dutch Daan and English-origin Alba presets | Yes, very low first-audio delay |
| [`samples/phonon`](samples/phonon) | [Phonon 40M Dutch](https://huggingface.co/gradium/phonon-40m-nl), Q8 on CPU — **non-commercial** | Built-in voice; Ingrid, Eva, Annemiek, Thijs, Rutger and Maarten | Yes |
| [`samples/audio8`](samples/audio8) | [Audio8 TTS Preview 0.6B](https://huggingface.co/Edge0/Audio8-TTS-Preview-0.6B-ONNX-INT4), ONNX INT4 on CPU | Clones the Ronnie/Kristin references | Yes, but much slower than real time on CPU |
| [`samples/kittentts2`](samples/kittentts2) | [KittenTTS 2](https://huggingface.co/KittenML/kitten-tts-2), MLX | `kitten-*`: DutchWeatherPresenter (nl), Maeve (en). `kitten-baker-*`: DutchBaker | No |
| [`samples/omnivoice`](samples/omnivoice) | [OmniVoice](https://huggingface.co/k2-fsa/OmniVoice) (`mlx-community/OmniVoice-bf16`, MLX) | Clones the female references | No |
| [`samples/lfm3-audio`](samples/lfm3-audio) | [LFM3-Audio-2B](https://huggingface.co/LiquidAI/LFM3-Audio-2B) ([4-bit MLX](https://huggingface.co/LiquidAI/LFM3-Audio-2B-MLX-4bit), MLX-VLM) | Dutch and American English female voice | No |
| [`samples/audio8-realistic-air`](samples/audio8-realistic-air) | [Audio8 TTS Realistic Air](https://huggingface.co/Edge0/Audio8-TTS-Realistic-Air) (community [8-bit MLX](https://huggingface.co/groxaxo/Audio8-TTS-Realistic-Air-MLX8-Selective)) | Built-in voice, Dutch and English | No |
| [`samples/higgs-tts3`](samples/higgs-tts3) | [Higgs TTS 3](https://huggingface.co/bosonai/higgs-tts-3-4b) (community [6-bit MLX](https://huggingface.co/whitelabel/mlx-q6-higgs-tts-3-4b)) | Built-in voice, Dutch and English | No |
| [`samples/voxcpm2`](samples/voxcpm2) | [VoxCPM2](https://huggingface.co/openbmb/VoxCPM2) (community [4-bit MLX](https://huggingface.co/mlx-community/VoxCPM2-4bit)) | Original female design plus five additional Dutch voice designs | Yes |
| [`samples/fish-s2-pro`](samples/fish-s2-pro) | [Fish Audio S2 Pro](https://huggingface.co/fishaudio/s2-pro) (community [8-bit MLX](https://huggingface.co/mlx-community/fish-audio-s2-pro-8bit)) | Built-in voice, Dutch and English | Yes |
| [`samples/supertonic3`](samples/supertonic3) | [Supertonic 3](https://huggingface.co/Supertone/supertonic-3), ONNX Runtime | Preset F1, Dutch and English | No |
| [`samples/orin`](samples/orin) | [Orin TTS](https://huggingface.co/iForge-Technologies/Orin-TTS), ONNX Runtime — **licensing requires clarification** | All ten multilingual presets, Dutch and English | No |
| [`samples/zonos3-mini`](samples/zonos3-mini) | [ZONOS3-Mini](https://huggingface.co/Zyphra/ZONOS3-Mini) (official ZeroGPU Space, **hosted**) | Clones the synthetic female Piper reference; three Dutch prompts available | Supported, buffered here |
| [`samples/zonos3-small`](samples/zonos3-small) | [ZONOS3-Small](https://huggingface.co/Zyphra/ZONOS3-Small) (official ZeroGPU Space, **hosted**) | Clones the synthetic female Piper reference; Dutch short prompt available | Supported, buffered here |
| [`samples/parkiet`](samples/parkiet) | [Parkiet](https://huggingface.co/pevers/parkiet) (Dutch Dia, MPS) | Clones the Dutch female reference | No, slow |
| [`samples/chatterbox`](samples/chatterbox) | [Chatterbox Multilingual V3](https://huggingface.co/ResembleAI/chatterbox) (MPS) | Clones the female references | No, slow |
| [`samples/kugelaudio`](samples/kugelaudio) | [KugelAudio-0-Open](https://huggingface.co/kugelaudio/kugelaudio-0-open) (PyTorch, CPU) | Voice encoded from the female references | No, slow |
| [`samples/fish-drama3`](samples/fish-drama3) | [Fish Audio Drama 3](https://huggingface.co/fishaudio/drama-3) (`mlx-community/fish-audio-drama-3-4bit`, MLX). **Built with Fish Audio.** | Clones the female references | Supported, not used here |
| [`samples/vibevoice`](samples/vibevoice) | [VibeVoice-Realtime-0.5B](https://huggingface.co/microsoft/VibeVoice-Realtime-0.5B) (MPS) — **research only** | Demo presets `nl-Spk1_woman`, `en-Emma_woman` (no cloning) | Yes, but slower than real time |

The cloning references are in [`references/`](references).

### Recent Dutch TTS models on Hugging Face

Checked the user-provided [Dutch text-to-speech trending list](https://huggingface.co/models?pipeline_tag=text-to-speech&language=nl&sort=trending)
on 2026-11-09. Applying a simple reproducible filter (created in 2026 and current
`trendingScore` of at least 7), then excluding models already represented here, surfaced these
five distinct models:

| Model | Created | Trend score | Status |
| --- | --- | ---: | --- |
| [Audio8 TTS Realistic Air](https://huggingface.co/Edge0/Audio8-TTS-Realistic-Air) | 2026-10-14 | 130 | Added; Dutch explicitly supported |
| [Higgs TTS 3](https://huggingface.co/bosonai/higgs-tts-3-4b) | 2026-06-04 | 15 | Added; Dutch explicitly supported |
| [VoxCPM2](https://huggingface.co/openbmb/VoxCPM2) | 2026-04-03 | 10 | Added; Dutch explicitly supported |
| [Fish Audio S2 Pro](https://huggingface.co/fishaudio/s2-pro) | 2026-03-09 | 8 | Added; Dutch included among additional supported languages |
| [Supertonic 3](https://huggingface.co/Supertone/supertonic-3) | 2026-05-06 | 7 | Added; Dutch explicitly supported |

Trend scores are a snapshot and change over time. Existing Dutch-capable trending entries such as
OmniVoice and Fish Audio Drama 3 were already represented. Model license terms are listed in
[SAMPLES-LICENSE.md](SAMPLES-LICENSE.md).

Whisper `large-v3-turbo-q8_0` transcribed all 30 LFM3 and new-model clips locally. The four new
MLX runs were broadly faithful to the Dutch prompts; Whisper heard "Godemorgen" in both long
Audio8 clips. Supertonic's Dutch long clips produced more ASR substitutions ("ADES" and
"Stationstraat"), and its English long clip rendered Utrecht as "Autrecht". LFM3's raw-number
Dutch long clip was heard as "44" and "Staciaanstraat"; these are ASR spot checks, not human
listening judgments.

### Observations (single listener, plus Whisper transcripts)

- **Normalise numbers before synthesis.** Pocket's Dutch pack and Audio8 garble raw digits:
  Whisper heard "Stationsstraat 24" as "Stationsstraat wauwer" (Pocket) and "Stassenstraat 64"
  (Audio8). Writing the number out (`nl-long-normalized`) fixed both. Piper (espeak-ng)
  expands digits itself; KittenTTS, OmniVoice, Parkiet, Chatterbox, KugelAudio and Fish
  Drama 3 read the raw "24" correctly, although Kitten's DutchBaker voice said "44". VibeVoice read "24" correctly,
  but in the normalised run Whisper heard "Tassonstraat" instead of "Stationsstraat". Dates, times, amounts and
  abbreviations need the same treatment.
- **Pocket TTS** (cloning the female Dutch reference) was the preferred Dutch voice in this
  evaluation: natural, streaming, and light enough to run alongside other work. Single seeds
  still vary occasionally.
- **Piper** is fast and robust. The multi-speaker `nl_NL-mls-medium` voice, however, handles
  short sentences poorly. In `nl-short`, every one of its 52 speakers garbles the final word
  "tien", and about half garble "Goedemorgen". Adding a clause ("…, zoals we hadden
  afgesproken.") fixed "half tien" for all 52 speakers and "Goedemorgen" for most. The
  phonemes are identical to Ronnie's, so this comes from the voice model, most likely from its
  training on long LibriVox audiobook clips. Ronnie, trained on clean single sentences, has no
  such problem.
- **OmniVoice, Parkiet and Chatterbox** all produced accurate Dutch, but none of them streams,
  so the whole reply is generated before playback.
- **KugelAudio** produced word-perfect Whisper transcripts for every prompt. It is a large
  model (about 19 GB of weights); on this Mac it ran on the CPU and was by far the slowest
  engine in the set, and it does not stream.
- **Fish Audio Drama 3** (4-bit MLX) also produced word-perfect transcripts, but inserted long
  silent pauses between sentences: up to about 2 s in `nl-long` and about 7 s in
  `nl-long-normalized`. The clips are published unedited. Whether this comes from the
  4-bit conversion, the mlx-audio port or the model itself was not investigated. Its weights
  are large and it needs a lot of unified memory.
- **Kitten's Dutch voices**: by pitch, DutchWeatherPresenter and DutchBaker sound female and
  GrandpaStory male. Whether they sound Netherlands Dutch or Flemish was not verified.
- Whisper writes a spoken "vierentwintig" back as "24", so transcripts confirm the words, not
  how natural they sound. Listen for yourself.

Phonon was added separately: Whisper `small` transcribed the Dutch prompts for both the
built-in and Eva voices, including the raw number, without an obvious omission; it rendered
"Stationsstraat" as "stationstraat". This is an ASR check, not a listening-quality assessment.

## Reproducing the samples

Most scripts write to `output/` (set `TTS_OUTPUT_DIR` to change it) and look for weights under
`models/` (set `TTS_MODELS_DIR`). Both folders are ignored by git. The LFM3-Audio runner writes
directly to its sample folder. Each engine needs its own Python environment;
[uv](https://docs.astral.sh/uv/) keeps them small and disposable.
Common options: `--prompts nl-short en` (prompt names or a language prefix), `--reference`
(a prefix in `references/`) and `--prefix` (output file prefix).

A warm-up sentence is synthesised first and discarded. Check your output with Whisper:

```sh
mkdir -p ~/models/whisper
hf download ggerganov/whisper.cpp ggml-large-v3-turbo-q8_0.bin --local-dir ~/models/whisper
WHISPER_MODEL=~/models/whisper/ggml-large-v3-turbo-q8_0.bin scripts/transcribe.sh output/*.wav
```

After adding or renaming samples, run `python3 scripts/build_pages.py` to regenerate
`index.html` (the player page) and the folder READMEs.

### Orin TTS

The ten presets are multilingual; they are not documented as Dutch-native speakers. The model
card warns that Elena has a bright high-frequency profile. Ryan's three Dutch outputs exceed
full-scale amplitude and may clip during playback; the original floating-point output is preserved.
Parakeet `parakeet-tdt-0.6b-v3` transcribed all ten Dutch short clips exactly after case and
punctuation normalization. It rendered `Stationsstraat` inconsistently in the long Dutch clips
and sometimes repeated or altered `Station Street` in English; those are ASR observations, not
confirmed pronunciation errors. The Orin clips have not been independently auditioned.
The [model card](https://huggingface.co/iForge-Technologies/Orin-TTS) and
[NOTICE](https://huggingface.co/iForge-Technologies/Orin-TTS/blob/e8c4a0e396212d2c1cee934d1ecb5deab8c47235/NOTICE.txt)
give conflicting licence information; see [SAMPLES-LICENSE.md](SAMPLES-LICENSE.md).

```sh
uv venv --python 3.12 .venv-orin
uv pip install --python .venv-orin/bin/python numpy==1.26.4 scipy==1.17.1 \
  soundfile==0.14.0 onnxruntime==1.32.0
hf download iForge-Technologies/Orin-TTS \
  --revision e8c4a0e396212d2c1cee934d1ecb5deab8c47235 --local-dir models/orin-tts \
  --include 'onnx/*' --include 'voice_styles/*' --include 'configs/*' \
  --include 'orin_tts/*'
. .venv-orin/bin/activate
python scripts/orin_tts.py
```

The script writes directly to `samples/orin/` using CPU, 8 inference steps, speed 1.0,
and seed 42. Use `--voice aria --prompts nl-short en-short` to generate a subset.

### Piper

```sh
uv venv .venv-piper && uv pip install -p .venv-piper piper-tts==1.8.0
# Download <voice>.onnx and <voice>.onnx.json from rhasspy/piper-voices into models/piper/
.venv-piper/bin/python scripts/piper_tts.py --voice nl_NL-ronnie-medium --prompts nl
.venv-piper/bin/python scripts/piper_tts.py --voice nl_NL-mls-medium --speaker-id 10 --prefix piper-female --prompts nl
.venv-piper/bin/python scripts/mls_speakers.py   # all 52 MLS speakers, with median pitch
```

Piper does not seed its sampling, so repeated runs differ slightly.

### Phonon 40M Dutch

Accept the gated [model card](https://huggingface.co/gradium/phonon-40m-nl) and authenticate
with Hugging Face before downloading. The weights and built-in voice are CC BY-NC 4.0,
for non-commercial use; the card does not specify separate output terms. These samples are
excluded from this repository's CC BY grant and shared for non-commercial comparison only.

```sh
uv venv .venv-phonon && uv pip install -p .venv-phonon ptts==0.8.4
hf download gradium/phonon-40m-nl config.json tokenizer.json tokenizer.model model.q8.gguf default-voice.safetensors \
  --revision 327dae12de9b8e6669f9a78ef0df08f13dc55b1d --local-dir models/phonon
hf download gradium/phonon-voices \
  voices/TMGTBijOEMQhDd6x.safetensors voices/xHb5UQPRvbzBPuhX.safetensors \
  voices/lrAO0rYsFwoBIdpH.safetensors voices/VsPYagmioRP34WvJ.safetensors \
  voices/7PHhi7FbtTtc6KqE.safetensors voices/bdMubAaVnuVJ9YoF.safetensors \
  --revision bedb08b99d9e5470eb17fc0005b0049c7e54f748 --local-dir models/phonon
.venv-phonon/bin/python scripts/phonon_tts.py
for voice in ingrid eva annemiek thijs rutger maarten; do
  .venv-phonon/bin/python scripts/phonon_tts.py --voice "$voice"
done
```

The script uses CPU, four threads, Q8, seed 42, temperature 0.3, and the runtime's default
Dutch text normalization. It streams the three Dutch prompts for the built-in voice or a
named voice to `output/phonon-nl-*.wav` or `output/phonon-<voice>-nl-*.wav`. The six named
embeddings are from the [Gradium voice catalogue](https://huggingface.co/gradium/phonon-voices)
(Apache-2.0); this does not change the Dutch model's non-commercial licence.
Copy outputs to `samples/phonon/` to publish a comparison.

### Regenerating the cloning references

The references are Piper outputs of the transcripts in `REFERENCES` (`scripts/common.py`):

| File | Piper voice | Command |
| --- | --- | --- |
| `piper-nl-reference.wav` | `nl_NL-ronnie-medium` | `piper_tts.py --voice nl_NL-ronnie-medium --prompts nl-short --reference` |
| `piper-en-reference.wav` | `en_US-kristin-medium` | `piper_tts.py --voice en_US-kristin-medium --prompts en-short --reference` |
| `piper-female-nl-reference.wav` | `nl_NL-mls-medium`, speaker id 10 (MLS speaker 12500) | `piper_tts.py --voice nl_NL-mls-medium --speaker-id 10 --prefix piper-female --prompts nl-short --reference` |
| `piper-female-en-reference.wav` | `en_US-ljspeech-medium` | `piper_tts.py --voice en_US-ljspeech-medium --prefix piper-female --prompts en-short --reference` |

Copy the result from `output/` to `references/`. Because Piper is unseeded, a regenerated
reference sounds the same but is not byte-identical.

### Pocket TTS (pockettts.cpp, Metal)

1. Accept the gate on [kyutai/pocket-tts](https://huggingface.co/kyutai/pocket-tts) and read
   its prohibited uses.
2. Build [pockettts.cpp](https://github.com/ServeurpersoCom/pockettts.cpp) with
   `cmake -B build -DGGML_METAL=ON && cmake --build build -j`.
3. Download a language pack, for example `pocket-tts-dutch-Q8_0.gguf`, from
   [Serveurperso/pocket-tts-GGUF](https://huggingface.co/Serveurperso/pocket-tts-GGUF).
4. Run one server per language, then the client (standard library only):

```sh
build/tts-server --model models/pocket/pocket-tts-dutch-Q8_0.gguf --device MTL0 --port 8093 &
python3 scripts/pocket_client.py --lang nl --server-pid $!
python3 scripts/pocket_client.py --lang nl --reference piper --prefix pocket
```

For the additional Dutch examples, the references are the existing synthetic
`nl-short` samples from the Apache-2.0 [Audio8 Realistic Air](https://huggingface.co/Edge0/Audio8-TTS-Realistic-Air)
and [VoxCPM2](https://huggingface.co/openbmb/VoxCPM2) models:

```sh
python3 scripts/pocket_client.py --lang nl --reference-wav samples/audio8-realistic-air/audio8-realistic-air-nl-short.wav --voice-name audio8-air --prefix pocket-audio8-air
python3 scripts/pocket_client.py --lang nl --reference-wav samples/voxcpm2/voxcpm2-nl-short.wav --voice-name voxcpm2 --prefix pocket-voxcpm2
```

These were generated with `pocket-tts-dutch-Q8_0.gguf` from
`Serveurperso/pocket-tts-GGUF` revision `b5a0115aee9658c110d747debb03edd548c4b9c7`
and pockettts.cpp revision `b68620a4c20b3118ec53f1150c6b16e3ed4d1424`, seed 42.
Whisper transcribed the street name incorrectly in the VoxCPM2-reference normalized long
sample and found errors around the address in both unnormalized long samples; listening
quality has not been independently assessed.

#### Official Dutch preset samples

The `pocket-preset-daan` and `pocket-preset-alba` samples use Kyutai's public six-layer
Dutch non-cloning checkpoint and precomputed preset embeddings, not the GGUF runtime above.
Daan is the Dutch default; Alba is based on an English-language recording, not a native Dutch
preset. Both are based on recordings of real speakers. See [SAMPLES-LICENSE.md](SAMPLES-LICENSE.md)
for provenance, attribution and rights considerations.

```sh
uv venv --python 3.12 .venv-pocket-presets
uv pip install -p .venv-pocket-presets 'pocket-tts==4.0.1' 'tokenizers==0.22.1'
hf download kyutai/pocket-tts-without-voice-cloning \
  languages/dutch/model.safetensors languages/dutch/tokenizer.json \
  languages/dutch/embeddings/daan.safetensors languages/dutch/embeddings/alba.safetensors \
  --revision 1e08e6a23401048648a9fdcfde2f89348215c2a7 --local-dir models/pocket-presets
.venv-pocket-presets/bin/python scripts/pocket_presets.py
```

The script uses CPU, four threads, seed 0 per prompt, temperature 0.3, one sampling step, no noise
clamp and EOS threshold -4.0. Use `--prompts nl-long nl-long-normalized` to select the long prompts.
Generated WAVs are written to `output/`; copy them to `samples/pocket/`
to update the player. These examples used Python 3.12 and PyTorch 2.16.0.
Whisper `small` transcribed both short and normalized long samples without an obvious omission.
In the raw-number long samples it heard Daan's address incorrectly and omitted the number and
city for Alba. This is an ASR spot check; the samples have not been independently auditioned.

The client registers and encodes a reference once, then sends its voice name for every
prompt. To reuse that same in-memory voice in another client run, keep the server running:

```sh
python3 scripts/pocket_client.py --lang nl --reuse-voice --voice-name audio8-air --prefix pocket-audio8-air
curl -X POST http://127.0.0.1:8093/v1/audio/speech \
  -H 'Content-Type: application/json' \
  -d '{"input":"Goedemorgen.","voice":"audio8-air","response_format":"wav"}' -o speech.wav
```

The registry is lost when the server stops; register again after restarting. To avoid
re-encoding across restarts, export the encoded state once and upload it instead of the WAV:

```sh
echo 'Een korte test.' | build/pocket-tts --model models/pocket/pocket-tts-dutch-Q8_0.gguf \
  --voice samples/audio8-realistic-air/audio8-realistic-air-nl-short.wav \
  --export-voice output/audio8-air.safetensors -o output/voice-test.wav
python3 scripts/pocket_client.py --lang nl --voice-state output/audio8-air.safetensors \
  --voice-name audio8-air --prefix pocket-audio8-air
```

Voice states are specific to their language pack.
See the [pockettts.cpp documentation](https://github.com/ServeurpersoCom/pockettts.cpp)
for the CLI and server API.

### Audio8 (ONNX, CPU)

Use the Python 3.11 ONNX runtime from the
[model repository](https://huggingface.co/Edge0/Audio8-TTS-Preview-0.6B-ONNX-INT4)
(`onnx_runtime/requirements.txt`, plus `tokenizers==0.22.2`) and start its server on port
8024. Check that the small `.onnx` graph files were downloaded: `hf download --include` can
fetch the `.data` files but miss the graphs. Then run `python3 scripts/audio8_client.py`.

### KittenTTS 2 (MLX)

```sh
uv venv .venv-kitten && uv pip install -p .venv-kitten kittenml
hf download KittenML/kitten-tts-2 --local-dir models/kitten
.venv-kitten/bin/python scripts/kitten_tts.py
```

Dutch runs with the built-in English text normaliser switched off.

### OmniVoice (MLX)

```sh
uv venv .venv-mlx && uv pip install -p .venv-mlx mlx-audio==0.6.1
.venv-mlx/bin/python scripts/mlx_clone.py
```

### LFM3-Audio-2B (MLX)

This run uses the smaller 4-bit MLX checkpoint (revision
`221ddc778422af5354d689b450f1a5e21d2b5616`), about 1.73 GB including its audio codec. The
model card recommends 8-bit for a better accuracy/size trade-off, but 4-bit fits comfortably
on this Apple Silicon machine. The checkpoint is
licensed under the [LFM Open License v1.0](https://huggingface.co/LiquidAI/LFM3-Audio-2B-MLX-4bit/blob/221ddc778422af5354d689b450f1a5e21d2b5616/LICENSE);
commercial use is limited to entities below USD 10 million in annual revenue. The
[sample README](samples/lfm3-audio/README.md) records the model and license details.

```sh
uv venv --python 3.12 .venv-lfm3
uv pip install -p .venv-lfm3 "mlx-vlm==0.7.11"
hf download LiquidAI/LFM3-Audio-2B-MLX-4bit --revision 221ddc778422af5354d689b450f1a5e21d2b5616 \
  --local-dir models/lfm3-audio-2b-mlx-4bit
.venv-lfm3/bin/python scripts/lfm3_audio_tts.py --model models/lfm3-audio-2b-mlx-4bit
# Remove this dedicated download after generation; samples and script remain in the repo.
rm -rf models/lfm3-audio-2b-mlx-4bit
```

### Recent Dutch trending models (MLX and ONNX)

The scripts for the four MLX conversions and Supertonic 3 share the canonical prompts. Install
the runtimes and download each pinned checkpoint into ignored `models/` directories:

```sh
uv venv --python 3.12 .venv-trending
uv pip install -p .venv-trending mlx-audio==0.6.4
uv venv --python 3.12 .venv-supertonic
uv pip install -p .venv-supertonic supertonic==1.3.1
hf download groxaxo/Audio8-TTS-Realistic-Air-MLX8-Selective --revision e37e231bd802c804c59b5ee25ef23f2d2195cba1 --local-dir models/audio8-realistic-air
hf download whitelabel/mlx-q6-higgs-tts-3-4b --revision 7a91348cfaf6847e3969c00348b09d2c5fc36c06 --local-dir models/higgs-tts3
hf download mlx-community/VoxCPM2-4bit --revision dc9e5c187858da5f4a13dc4c247e297339216381 --local-dir models/voxcpm2
hf download mlx-community/fish-audio-s2-pro-8bit --revision c8d4481b3f7cbfe64d855c8b7cda7739502fc3ff --local-dir models/fish-s2-pro
hf download Supertone/supertonic-3 --revision 3cadd1ee6394adea1bd021217a0e650ede09a323 --local-dir models/supertonic-3
.venv-trending/bin/python scripts/dutch_tts_trending.py --engine audio8-realistic-air --engine higgs-tts3 --engine voxcpm2 --engine fish-s2-pro
.venv-supertonic/bin/python scripts/dutch_tts_trending.py --engine supertonic3
```

`--engine` can be repeated to select a subset; `--prompts` accepts the canonical prompt names.
Each model's exact revision and generation settings are recorded in `scripts/dutch_tts_trending.py`.

To regenerate the five additional VoxCPM2 Dutch voice designs using the same runtime and
checkpoint, run `.venv-trending/bin/python scripts/voxcpm2_voices.py`. The script records the
voice descriptions, seeds and settings; `--voice` selects a particular design. It generates
each long sample from a description and uses that synthetic sample as the reference for the
short and normalized samples. The labels describe the intended voices, not fixed presets;
voice similarity and adherence to the descriptions can vary.
Whisper `small` transcriptions sometimes rendered "uw" as "je" and "Stationsstraat" as
"Stationstraat"; the samples have not been independently auditioned.

### ZONOS3-Mini and ZONOS3-Small (official hosted inference)

Both checkpoints support Dutch and English. These are exceptions to the local Apple Silicon
workflow: the WAVs were generated on 2026-12-26 through the official
[Mini Space](https://huggingface.co/spaces/Zyphra/ZONOS3-Mini) and
[Small Space](https://huggingface.co/spaces/Zyphra/ZONOS3-Small), using the existing synthetic
female Piper references, seed 42, buffered mono 44.1 kHz PCM16 audio and standard server sampling
defaults. Small is a 61B-total/3.9B-active MoE; no local performance claims are made here.

Provenance: Mini's Space source revision was
`f439833ec2f1af043ca39f51bb5ffab76fda718c` and its capabilities exposed the model revision
`8843977b1f3340c2bd8d7082692809ad5189e33c` with the `keep2_plain` decoder.
Small's Space source revision was `95a0e3276910417e041819ab2b31307bc9fd7066`; its application loads the
NVFP4 expert checkpoint (the Hub model's observed revision was
`39209811e793187767dc8cd633aee2314c5b44ae`, but the exact served weights hash was not exposed).
Both Space source and served model may change. The Mini raw-number and spelled-out Dutch long
WAVs are byte-identical because its default language-aware text normalization is enabled.
A local faster-whisper base (Dutch, INT8 CPU) spot check recognized the address as
"stationstraat 24" and the full appointment text in both Mini long clips. It heard
"Goedenmorgen, u afspraak is morgen om half 10" in Mini short and "Goedenmorgen, uw afspraak
is morgen om half 10" in Small short. The long clips included an extra "u" in the ASR
transcript. These are ASR observations, not independent human listening judgments. All WAVs
were checked for non-empty PCM and no full-scale clipping.

The anonymous ZeroGPU quota was exhausted after three Dutch Mini samples and one Dutch Small
sample. No English clips or missing Small clips are claimed or linked. To complete or reproduce
the samples, run the following; existing files are skipped unless `--overwrite` is set.
An optional `HF_TOKEN` environment variable provides standard Hugging Face authentication;
consult your own [ZeroGPU quota](https://huggingface.co/docs/hub/spaces-zerogpu) before running.
The synthetic reference WAVs and the canonical prompts are sent to the public official Space.

```sh
python3 scripts/zonos3_tts.py --model mini
python3 scripts/zonos3_tts.py --model small
python3 scripts/build_pages.py
```

For local inference instead, see the [Mini upstream MLX/GGML runtime](https://github.com/Zyphra/ZONOS3-Mini)
and the [Small upstream runtime](https://github.com/Zyphra/ZONOS3-Small). No local inference
was tested for either of these samples.

### Parkiet (MPS)

Needs `torch` and `transformers==4.57.6` (`DiaForConditionalGeneration`). The weights and the
`descript/dac_44khz` codec download on first use.
`python scripts/parkiet_tts.py`.

### Chatterbox Multilingual V3 (MPS)

The PyPI release (0.1.7) pins torch 2.6 and loads only the v2 model. Install the GitHub
version without its pins instead:

```sh
uv venv .venv-cb && uv pip install -p .venv-cb --no-deps git+https://github.com/resemble-ai/chatterbox@5de7a54a
uv pip install -p .venv-cb torch==2.11.0 torchaudio==2.11.0 transformers==5.2.0 librosa==0.11.0 \
  s3tokenizer diffusers==0.29.0 resemble-perth conformer==0.3.2 pyloudnorm omegaconf "numpy<2.4" \
  huggingface_hub safetensors
.venv-cb/bin/python scripts/chatterbox_tts.py
```

On MPS, memory use can grow very large; close other GPU workloads.

### KugelAudio-0-Open

Install [kugelaudio-open](https://github.com/Kugelaudio/kugelaudio-open) (MIT) in its own
environment; the first run downloads about 19 GB from
[kugelaudio/kugelaudio-0-open](https://huggingface.co/kugelaudio/kugelaudio-0-open) and the
Qwen2.5 tokenizer.

```sh
uv venv .venv-kugel && uv pip install -p .venv-kugel kugelaudio-open
.venv-kugel/bin/python scripts/kugelaudio_tts.py
# Apple Silicon GPU instead of the CPU (much faster, still slower than real time):
PYTORCH_ENABLE_MPS_FALLBACK=1 .venv-kugel/bin/python scripts/kugelaudio_tts.py --device mps --dtype bfloat16
```

The script encodes `references/piper-female-{nl,en}-reference.wav` into voice caches,
penalises the early speech-end token (as the upstream examples do) and seeds each prompt.
Tested with torch 2.9.1 and transformers 4.57.3. Outputs carry an inaudible AudioSeal
watermark, added by the package.

### Fish Audio Drama 3 (MLX, 4-bit)

**Built with Fish Audio.** Read the
[Fish Audio Community License](https://huggingface.co/mlx-community/fish-audio-drama-3-4bit/blob/main/LICENSE)
first. The 4-bit conversion by the mlx-community needs about 22 GB of disk space and a Mac
with plenty of unified memory.

```sh
uv venv .venv-mlx && uv pip install -p .venv-mlx mlx-audio==0.6.1
.venv-mlx/bin/python scripts/mlx_clone.py --model mlx-community/fish-audio-drama-3-4bit \
  --prefix fish-drama3 --no-language --extra '{"temperature":0.7,"top_p":0.7,"top_k":30}'
```

Older Fish models were not included: Fish Speech 1.5 is CC BY-NC-SA 4.0, and OpenAudio S2 Pro
uses a research and non-commercial licence.

### VibeVoice-Realtime-0.5B (research only)

The model card limits
[microsoft/VibeVoice-Realtime-0.5B](https://huggingface.co/microsoft/VibeVoice-Realtime-0.5B)
to research use, and calls Dutch an experimental, unsupported language. The samples in
`samples/vibevoice/` are shared only as a research reference for comparison. They are not
covered by this repository's CC BY grant, and must not be used in products or real-world
applications.

`scripts/vibevoice_tts.py` reproduces the listening trial with the upstream demo voices
(`nl-Spk1_woman`, `en-Emma_woman`). It needs `torch==2.7.1` (newer versions reject the voice
presets) and a checkout of [microsoft/VibeVoice](https://github.com/microsoft/VibeVoice).

The card says an audible AI disclaimer is embedded in every output. None is audible in these
files, and the open-source `vibevoice` package contains no disclaimer or watermark code. The
output was saved unmodified; nothing was removed.

## Voice cloning and consent

Most engines here clone the Piper references in `references/`. Those are synthetic voices,
but `piper-female-nl-reference.wav` comes from `nl_NL-mls-medium` speaker 12500, a model voice
trained on audiobook recordings by a LibriVox volunteer (released via MLS under CC BY 4.0).
The clones therefore may resemble that reader. Several model licences (Pocket TTS,
KugelAudio, Fish Audio) forbid imitating an identifiable person without consent; this
repository treats the Piper voice as synthetic, but if you build a product, prefer a
reference voice you recorded yourself with consent.

## Licences and attribution

- **Code** (`scripts/`): [MIT](LICENSE).
- **Audio** (`samples/`, `references/`): [CC BY 4.0](SAMPLES-LICENSE.md), except Phonon and
  VibeVoice; see the attribution and per-model terms there. In short:

| Engine | Code / runtime | Weights | Notes on outputs |
| --- | --- | --- | --- |
| Piper | `piper-tts` GPL-3.0-or-later (install it yourself) | Ronnie CC0; Kristin and LJ Speech public domain; `nl_NL-mls-medium` trained on MLS (CC BY 4.0) | MLS samples require attribution |
| Pocket TTS | pockettts.cpp MIT | CC BY 4.0, gated, with prohibited uses | No cloning without consent; don't present output as a genuine recording |
| Phonon 40M Dutch | ptts MIT OR Apache-2.0 | CC BY-NC 4.0, gated | Model card gives no separate output terms; samples are a non-commercial comparison and not under this repository's CC BY grant |
| Audio8 | Apache-2.0 | Apache-2.0 + NOTICE | — |
| KittenTTS 2 | Stellon Labs Community License | Same | Free for research and non-commercial use; commercial use needs registration and ends above $1M revenue or funding; outputs may not train other models; "Powered by KittenML" |
| OmniVoice | Apache-2.0 | No separate licence stated; audio tokenizer under the Boson Higgs Audio 2 Community License | Outputs may not be used to improve other LLMs |
| Parkiet | MIT; DAC codec MIT | RAIL-M (use restrictions) | — |
| Chatterbox | MIT | MIT | Carries an inaudible Perth watermark |
| KugelAudio | MIT | MIT | Card prohibits deepfakes and impersonation without consent; inaudible AudioSeal watermark |
| LFM3-Audio-2B | MLX-VLM `0.7.11` | [LFM Open License v1.0](https://huggingface.co/LiquidAI/LFM3-Audio-2B-MLX-4bit/blob/221ddc778422af5354d689b450f1a5e21d2b5616/LICENSE) | Commercial use is limited to entities below USD 10 million in annual revenue; see the full license |
| ZONOS3-Mini / Small | Zyphra official Hugging Face Spaces | Apache-2.0 | Synthetic female Piper references; MLS attribution applies to Dutch clones |
| Fish Audio Drama 3 | mlx-audio MIT | Fish Audio Community License v1.0 | "Built with Fish Audio"; no imitating an identifiable person without consent; outputs may not train speech or foundation models; commercial use only below USD 500k revenue; hosted services need a separate licence |
| VibeVoice | MIT | MIT metadata, but the card limits use to research | Samples are a research reference only; not CC BY |

Check each model's own card before using it: licences change, and this table is a summary,
not legal advice.
