<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/pen15-hero.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/light/pen15-hero.svg" />
  <img alt="Pen15 — The 15 Laws of Penetration" src="./assets/pen15-hero.svg" width="100%" />
</picture>

<p>
  <img src="https://img.shields.io/badge/Pen-15-ff9000?style=for-the-badge&labelColor=000000" alt="Pen15" />
  <img src="https://img.shields.io/badge/THE%2015%20LAWS-OF%20PENETRATION-ff2a85?style=for-the-badge&labelColor=000000" alt="The 15 Laws of Penetration" />
  <img src="https://img.shields.io/badge/MODES-SOFT%20vs%20HARD-ff9000?style=for-the-badge&labelColor=000000" alt="Soft vs Hard Mode" />
  <img src="https://img.shields.io/badge/SCRIPTS-0%20REAL%20PAYLOADS-ffffff?style=for-the-badge&labelColor=000000" alt="Zero Real Payloads" />
</p>

*Strictly the markdown concept — **not** operational scripts.*

</div>

Includes an intentionally underwhelming 3-line bash wrapper (`pen15.sh`) that just launches an underwhelming Python script (`pen15.py`) that just prints [`pen15.md`](./pen15.md) to `stdout` for piping into a terminal matrix loop.

## Modes

- **`soft`** *(default)* — prints `pen15.md` once cleanly to `stdout` for piping (`0/15` gates).
- **`hard`** — prints `pen15.md` in an endless terminal loop (`Ctrl-C` to exit; clean `SIGPIPE` exit when piped).

## Usage

```bash
# soft mode (pipeable)
./pen15.sh soft

# hard mode (endless matrix loop)
./pen15.sh hard

# zero-clone preview
curl -s https://raw.githubusercontent.com/Antonio-Parada/pen15/main/pen15.md
```

See [`pen15.md`](./pen15.md) for the full 15 Laws concept.
