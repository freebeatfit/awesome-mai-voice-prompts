# Source and verification notes

- The catalog contains 36 recipes across nine use-case categories, with 33 Freebeat originals and three published examples from fal and Microsoft AI.
- MAI-Voice-2.1 and MAI-Voice-2.1-Flash share the same inputs. The supplied `data/mai-voice-styles.tsv` is the source of truth for all 97 voice IDs and their supported styles, and `scripts/validate.py` enforces every recipe pair.
- The models were released on Microsoft Foundry on 2026-10-01 and became available on fal on 2026-12-21. fal lists $22 / $15 per 1M characters. Inputs are `text` 1–5,000 characters, `voice`, optional `style`, and `output_format` as mp3, wav or ogg_opus at 24 kHz mono.
- Freebeat runs MAI-Voice-2.1 and MAI-Voice-2.1-Flash. The catalog links to the MAI-Voice-2.1 page on Freebeat, and `python3 scripts/validate.py --refresh-freebeat-links` refreshes every README and `SKILL.md` destination from `data/config.json`.
- Sources: [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/mai-voices), [fal MAI-Voice-2.1](https://fal.ai/models/microsoft/mai-voice-2.1/text-to-speech), [Microsoft AI](https://microsoft.ai/models/mai-voice-2/), and the [Microsoft Tech Community announcement](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/build-expressive-voice-experiences-with-new-mai-models-in-microsoft-foundry/4524637).
