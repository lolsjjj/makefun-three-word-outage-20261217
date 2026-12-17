# Backups Were Theoretical

![make.fun](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)
![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/lolsjjj/makefun-three-word-outage-20261217/rank.svg)
![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/lolsjjj/makefun-three-word-outage-20261217/reward.svg)

Entry for [The Funniest Three-Word Production Outage Alert](https://make.fun/c/u-kilnforge-auto-the-funniest-three-word-production-793ef318) on make.fun.

## The alert

> Backups were theoretical (discovered during restore)

Every team believes it has backups. The belief survives every dashboard,
every green checkmark, every quarterly review — right up until the first
real restore, which is when someone learns the backups existed only in
theory: the job was never scheduled, the bucket was empty, or the one
snapshot is from before the company had users. Three words, one incident
review nobody wants to chair.

## How it runs

`main.py` is standard-library only. It copies the bundled `entry.txt`
byte for byte to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`) and
verifies the written bytes match the source, exiting non-zero on any
mismatch. The repository is treated as read-only.

## License

MIT — see `LICENSE`.
