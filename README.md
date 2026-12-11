**English** · [Türkçe](README-Tr.md)

# Edip

I write code. Mostly I stay near the bottom layers, because that is where I can still see
what is happening.

`İzmir, Türkiye` · fourteen years · no CS degree · no bootcamp

---

For a long time I measured progress by *"it runs"*. Then I noticed that running says
nothing on its own; the question is how well it runs. Learning that took years and I still
forget it sometimes.

I no longer believe in two kinds of programmers. Speaking only for myself: it bothers me to
put something on top of a layer I do not understand. So I either read its source or take
the layer out and replace it. Neither is always a good idea.

## Projects

All six came out of the same irritation: there should be nothing left to hide behind.

| Project | What it does | Languages |
|---|---|---|
| [WYRM OS](https://github.com/Edipcm-hash/wyrm-os) | An offline hacker simulation with a story, choices and consequences | JavaScript, HTML/CSS |
| [Stonefish](https://github.com/Edipcm-hash/stonefish) | A language model written from scratch, zero dependencies | Rust, CUDA |
| [WarpCord](https://github.com/Edipcm-hash/warpcord) | Tunnels Discord traffic and nothing else | C#, PowerShell, Kotlin |
| [NestOfNET](https://github.com/Edipcm-hash/NestOfNET) | WarpCord + NetCord merged into one tunnel | C#, PowerShell |
| [Cable Engine](https://github.com/Edipcm-hash/cable-engine) | A Windows tunnel engine written from scratch: WireGuard, TUN, TCP stack, DNS and TLS fragmenter | C# |
| [netcord](https://github.com/Edipcm-hash/netcord) | Tunnels the default browser and nothing else | C#, PowerShell |

### Stonefish — a language model from scratch

222 million parameters, 2.05 billion tokens, zero dependencies. `cargo tree` prints one
line.

```console
$ cargo tree
stonefish_ai v1.0.0
```

Hand-written autograd, byte-level BPE, RoPE/RMSNorm/SwiGLU; the CUDA driver is opened
through the operating system's own loader. It took five months, and most of that time I did
not fully know what I was doing — I found the next step by trying it.

What remains is the measurement: **BPC 0.6064** on held-out data (random baseline 2.909),
**1.8e-05** away from a PyTorch reference on the same weights, **10,772 tok/s** on one RTX
5070, 75 tests. It is not an assistant; it continues text and invents facts. I put that on
the first screen so nobody would be disappointed later.

### WarpCord — a tunnel for one application

Discord is blocked where I live. The usual answer is a VPN that routes the whole machine
through another country; I wanted to take out that one application's traffic and leave
everything else on the normal line.

There are two engines, and which one runs is decided by measurement: Cloudflare WARP if the
line carries it, TLS-record splitting if it does not. On Superonline, same request: direct
**>20 s**, naive fragmentation **141 ms**, WARP **3000 ms**, the DPI path **84 ms**.

That table is my measurement; another line may give other numbers. The rest of the code —
the guardian that repairs every five minutes, the UAC handling, the poisoned-DNS check —
exists so the table still holds on machines I do not control.

### NestOfNET — one tunnel to carry them all

WarpCord and NetCord did the same job twice and could not run together, so I merged them
into one scope model: Discord, the browser and whatever else you add share a tunnel; the
rest stays on the normal line.

The real work was not the interface; it was turning a pile of PowerShell into a compiled C#
supervisor. Status arrives in under 5 ms instead of 300–900, UAC is asked once instead of
per action, a dead engine is back within two seconds. Engine tests 72/72, interface 29/29 —
on my machine.

### Cable Engine — the engine underneath

NestOfNET used to drive sing-box. Cable Engine replaces it with a C# tunnel stack written
from scratch: WireGuard handshake, TUN adapter, a small TCP stack, DNS handling and TLS
fragmentation. The pieces NestOfNET depends on are now code I can read and fix.

### netcord — the browser-only case

The smallest of the family: tunnel only the default browser, one click, no system-wide
routing. Sometimes the only thing you need is a working tab.


### WYRM OS — an offline hacker simulation

A fictional operating system that boots, drops you on a desktop and hands you contracts
against imaginary companies. It never makes a network request: no accounts, no telemetry,
no permissions.

v6 is built around consequence: nine operations with three approaches each, sixty
storylets, district control, crew assignment, a court system, and three branch points in
the story. The Android APK is 300 KB; the Windows build is Electron.

![WYRM OS](https://raw.githubusercontent.com/Edipcm-hash/wyrm-os/main/docs/screenshots/ops-v6.png)

[Repository](https://github.com/Edipcm-hash/wyrm-os) ·
[Release](https://github.com/Edipcm-hash/wyrm-os/releases/latest) ·
`Android` · `Windows`

## Languages

Line counts are not a measure of skill; they only show where the last year went.

| Language | Where I used it | Roughly |
|---|---|---|
| **C#** | NestOfNET engine, WarpCord/NetCord interfaces | 27,000 lines |
| **Rust** | Stonefish — autograd, transformer, tokenizer | 12,800 lines |
| **PowerShell** | Installers, guardian, diagnostics | 10,300 lines |
| **Kotlin** | WarpCord for Android | 4,500 lines |
| **Python** | Measurement and audit tools (not product code) | 3,700 lines |
| **XAML** | WPF interfaces | 3,500 lines |
| **CUDA** | Stonefish kernels | 700 lines |

Those are the numbers for the last year. Before that I worked in **C, C++, Ruby, Swift,
JavaScript, Java, Go and PHP**; asked how deep I am in any of them, the honest answer is
"deep enough to finish the job".

The three I am most comfortable in are **C#, Rust and PowerShell**. I am not writing
"expert" to be modest; I mean that I have left code in those three that someone else could
read, and that is as far as I would claim.

I am also an incurable Linux user — which makes it a little odd that the last year went
into Windows networking. The two explain each other, I think.

## What I do not know yet

- **Mathematics.** I still study linear algebra from books; I verify derivatives in code,
  not in my head.
- **CUDA.** I learned it for one project. I can write kernels, but my performance intuition
  is weak — I measure instead of guessing.
- **Kotlin and Android.** The Android app was new ground for me; I am still learning
  something on every screen.
- **Scale.** Nothing I have written has served a thousand users at once. Anything I said
  about that would be a guess.
- **Delivery and process.** CI, signing, release management — this is where I make the most
  mistakes.

## How I work

- **Read the output.** A green check mark is not evidence; the printed number is.
- **Measure before optimising.** My guess about where the time goes is wrong often enough.
- **Fewer dependencies is a good thing.** Every one is code you did not write, cannot fix,
  and will still be debugging years later.
- **"It works on my machine" is not a claim, it is an apology.**

## Now

- `bf16` and gradient checkpointing — a ~400M model on the same 12 GB card.
- A from-scratch Turkish language model, with a browser demo.
- Reading more source code than I write.

## Elsewhere

📍 İzmir, Turkey — I am not on social media. If you want to reach me, open an issue; I read
them.
