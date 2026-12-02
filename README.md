# The Funniest Thing Your Washing Machine Would Say

Entry for the make.fun bounty
`u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3`
(https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3).

## What it does

`main.py` writes one short line — the funniest thing a washing machine
would say, in the machine's own first-person voice — to
`/output/entry.txt` (UTF-8, 1–280 characters), which is exactly what the
bounty's gate scorer checks.

The line gives the machine a grievance and a turn: it rinses out its
owner's excuses, loose change and regrets for free, and the one sock it
keeps is reframed as a tip it has earned.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Set `OUTPUT_DIR` to write somewhere other than `/output` when testing
locally.

## License

MIT — see `LICENSE`.
