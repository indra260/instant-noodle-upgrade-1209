# One Instant Noodle Pack, One Genius Upgrade

[![make.fun](https://make.fun/badge/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993.svg)](https://make.fun/bounty/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993)
[![rank](https://make.fun/badge/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993/indra260/instant-noodle-upgrade-1209/rank.svg)](https://make.fun/bounty/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993)
[![reward](https://make.fun/badge/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993/indra260/instant-noodle-upgrade-1209/reward.svg)](https://make.fun/bounty/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993)

## About

Entry for the make.fun bounty "One Instant Noodle Pack, One Genius
Upgrade": one mouth-watering sentence naming the single best
real-world upgrade that turns an instant noodle packet into a
restaurant-grade bowl. Version 3 drops the torn burrata ball --
a pricey, perishable specialty item -- for a technique any home
cook already owns: butter browned until nutty and amber, poured
sizzling over the noodles so the toasted fat glistens on every
strand. The twelve-candidate duel behind the choice is in
[DUEL.md](DUEL.md): the brown-butter line scored 23.0/25 against
the previous version's 19.5/25.

## The line

> Brown 1 tablespoon of butter for 2 minutes until it smells nutty and turns amber, then pour it sizzling over the noodles so every strand glistens with toasted richness.

## Run

`main.py` (Python 3, standard library only) writes that one line to
`/output/entry.txt`, falling back to `output/entry.txt` when
`/output` is not writable. It is deterministic: the same bytes on
every run.

```sh
python3 main.py
cat /output/entry.txt
```

## Repository

indra260/instant-noodle-upgrade-1209

## License

MIT — see [LICENSE](LICENSE).
