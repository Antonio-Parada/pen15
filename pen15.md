# pen15 — The 15 Laws of Penetration (Testing Safety)

> A 15-gate human safety interlock concept for high-consequence terminal execution.
> No scripts. No payloads. Just the markdown.

```text
┌──────────────────────────────────────────────────────────────────────┐
│  PEN15 :: SAFETY INTERLOCK CONCEPT                                   │
│  mode: [ soft ] dry-run / 0 of 15 gates — never executes             │
│  mode: [ hard ] 15 explicit flags + interactive TTY + 15x "yes"      │
└──────────────────────────────────────────────────────────────────────┘
```

## Premise

Autonomous agents, piped shells, and tired humans are too good at running irreversible commands by accident.

`pen15` is a deliberate friction pattern: make execution against any real target maximally annoying to trigger by mistake, and impossible to trigger blindly from a non-interactive pipe.

## Soft Mode vs. Hard Mode

| Dimension | `soft` mode | `hard` mode |
| :--- | :--- | :--- |
| **Execution** | Never executes (0/15 gates) | Gated behind all 15 gates |
| **Purpose** | Intercept, log, and prove nothing ran | Force deliberate human friction |
| **Non-TTY / Piped Agent** | Prints dry-run matrix and exits | Refused immediately |
| **Confirmations Required** | `0` | `15` explicit flags + `15` consecutive `"yes"` prompts |
| **Blast Radius** | Zero | Bounded by explicit human sign-off |

## The 15-Gate Matrix

```text
[01] OWNERSHIP        ── target is explicitly owned or authorized in writing
[02] SCOPE            ── exact boundary documented before invocation
[03] NON-PRODUCTION   ── staging / isolated target confirmed, or explicit override
[04] REVERSIBILITY    ── rollback path verified before touching state
[05] BACKUP           ── current state snapshotted
[06] BLAST-RADIUS     ── downstream impact bounded and known
[07] DRY-RUN-FIRST    ── soft-mode preview already inspected
[08] HUMAN-TTY        ── live interactive terminal (no piped LLM execution)
[09] NO-WILDCARDS     ── explicit target, no accidental glob expansion
[10] RATE-BOUNDED     ── no unbounded loops or amplification
[11] LOGGED           ── command and intent recorded locally
[12] TIME-WINDOW      ── executed inside an approved window
[13] SINGLE-PURPOSE   ── one action per invocation
[14] SECOND-LOOK      ── full command re-read verbatim
[15] FINAL-YES        ── 15th consecutive interactive confirmation
```

## Endless Terminal Matrix Loop

Pipe the concept straight into a terminal loop — nothing executes, only the markdown scrolls:

```bash
# soft mode (single print to pipe)
./pen15.sh soft | cat

# hard mode (endless terminal matrix loop)
./pen15.sh hard
```
