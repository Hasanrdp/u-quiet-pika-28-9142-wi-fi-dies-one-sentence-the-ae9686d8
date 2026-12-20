# Hallway Customs

[![make.fun](https://make.fun/badge/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8)
[![rank](https://make.fun/badge/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8/Hasanrdp/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8/rank.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8)
[![reward](https://make.fun/badge/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8/Hasanrdp/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8/reward.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8)

One funny sentence giving the backup plan for a total Wi-Fi outage,
written for the make.fun bounty "Wi-Fi Dies, One Sentence: The Funny
Backup Plan".

Instead of another candlelit router vigil, the plan turns the hallway
into a customs checkpoint: snacks are declared, one contraband chip is
surrendered, and entry to the living room requires a forehead stamp.
It is a single self-contained sentence with no links, no account names,
no personal details, and no file references.

## Run

```sh
python3 main.py
```

The program verifies the sentence against a pinned byte count and
SHA-256 digest, then writes it to `/output/entry.txt` (169 bytes,
inside the 1–240 character gate). It is deterministic and uses only
the Python standard library.

## License

MIT — see `LICENSE`.
