**English** · [Türkçe](README-Tr.md)

# Edip

**I build the layer underneath.**

Rust and CUDA when the result has to be exact. C# and Windows internals when it has to
be invisible.

`İzmir, Türkiye` · fourteen years of code, no CS degree, no bootcamp

---

There are two kinds of programmers: the ones who trust the abstraction, and the ones who
end up reading its source at midnight. I am the second kind. It has cost me five months
at a time.

For years I measured progress by *"it runs"*. That is the least interesting sentence you
can say about software. The interesting ones start with a number.

## The same problem twice

Two projects have eaten most of the last year, and on the surface they share nothing: one
trains a language model, the other smuggles a chat app through a hostile network.

They are the same problem. I want the version of a system that has nothing to hide
behind — no framework standing in for understanding, no VPS standing in for a route, no
layer I cannot open when it misbehaves.

## Selected work

### [Stonefish](https://github.com/Edipcm-hash/stonefish) — a language model with an empty dependency tree

222,331,904 parameters. 2,047,457,313 training tokens. Zero dependencies.

```console
$ cargo tree
stonefish_ai v1.0.0
```

That is the whole tree. No PyTorch, no `candle`, no `cudarc` — the CUDA driver is loaded
at runtime through the operating system's own loader, because I wanted to know what the
frameworks had been doing for me. Hand-written autograd, byte-level BPE,
RoPE/RMSNorm/SwiGLU. Five months: 10,328 lines of Rust, 711 of CUDA, 1,415 of FFI.

It is not an assistant. It continues English text and invents facts fluently; saying so on
the first screen was part of the work. What I can defend is the measurement: **BPC 0.6064**
on held-out data against a random baseline of 2.909, PyTorch parity within **1.8e-05** on
identical weights and batches, **10,772 tok/s** on one RTX 5070, 75 tests — 32 of them
numerical gradient checks.

[English](https://github.com/Edipcm-hash/stonefish/blob/main/README-Eng.md) ·
[Türkçe](https://github.com/Edipcm-hash/stonefish/blob/main/README-Tr.md)

### [WarpCord](https://github.com/Edipcm-hash/warpcord) — a tunnel that only knows one word

Discord is blocked where I live: DNS poisoning plus SNI filtering. The usual answer is a
VPN that routes the entire machine through another country. I wanted the opposite — one
application, one destination, everything else untouched.

Two engines, chosen by measurement rather than belief. **WARP** when the line carries
Cloudflare's tunnel; **TLS-record splitting** when WARP itself is filtered, because DPI
cannot read a hostname that never appears in a single record. No VPS, no account, no
driver in the second mode.

On Superonline, with the same request: direct **>20 s**, naive fragmentation **141 ms**,
WARP **3000 ms**, the DPI path **84 ms**. That table is the project. Everything else —
the guardian that repairs every five minutes, the UAC dance, the poisoned-DNS detection —
exists to make the table true on a machine I do not control.

### [NestOfNET](https://github.com/Edipcm-hash/NestOfNET) — one tunnel to carry them all

WarpCord and netcord solved the same problem twice and could not run together, so I merged
them into a single scope model: Discord, the default browser, and whatever else you add
share one tunnel; the rest stays on the normal line.

The interesting part is not the UI. It is **NestCore**, a compiled C# supervisor that
replaced a pile of PowerShell: status in under 5 ms instead of 300–900, UAC once instead of
per action, a two-second watch that restarts a dead engine, and a five-minute guard behind
that. Engine self-test **72/72**, interface **29/29** — and when I killed `sing-box` on
purpose, the tunnel was back before the next second ended and the event was in the log.

### [netcord](https://github.com/Edipcm-hash/netcord) — the browser-only case

The smallest of the family: tunnel only the default browser, one click, no system-wide
routing. It exists because sometimes the only thing you need is a working tab.

## What I don't do

- Ship a demo without a number.
- Add a dependency to avoid reading a specification.
- Call something "production-ready" because it survived one run.
- Write a README that hides the limitation on page three.

## How I work

- **Read the output.** A green check mark is not evidence; the printed number is.
- **Measure before optimising.** My guess about where the time goes is wrong surprisingly
  often.
- **Fewer dependencies is a feature.** Every one you add is code you did not write, cannot
  fix, and will still be debugging in five years.
- **"It works on my machine" is not a claim, it is an apology.**

## Now

- `bf16` and gradient checkpointing — the honest path to a ~400M model on the same 12 GB
  card.
- A from-scratch Turkish language model, with a browser demo.
- Reading more source code than I write. Still the fastest way to learn.

## Elsewhere

📍 İzmir, Turkey — I am not on social media. If you want to reach me, open an issue; I read
them.
