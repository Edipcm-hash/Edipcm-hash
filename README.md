<div align="center">
  <img src="assets/hero-en.gif" alt="Edip — tunnels, engines, language models, vaults, worlds" width="100%">
</div>

<p align="center">
  <b>English</b> · <a href="README-Tr.md">Türkçe</a> · <a href="ABOUT.md">the long version</a>
</p>

<h3 align="center">I build the layers I depend on — from the socket up.</h3>

<p align="center">
  <code>İzmir, Türkiye</code> · <code>C#</code> · <code>Rust</code> · <code>Kotlin</code> · <code>CUDA</code>
</p>

I'm **Edip**. I write tunnels, engines, language models and small worlds from scratch: few
dependencies, measured numbers, no layer I can't read. Everything below is mine — from the wire
format up to the window.

<div align="center">
  <img src="assets/terminal.gif" alt="terminal: cargo tree, cable.exe --selftest, cargo test" width="620">
</div>

---

## Projects

<table>
<tr>
<td width="50%" valign="top">
  <a href="https://github.com/Edipcm-hash/cable-engine"><img src="assets/cards/cable-engine.png" alt="Cable Engine" width="100%"></a>
  <h3>Cable Engine</h3>
  <p><b>C# · MIT · v2.0.0</b><br>
  A Windows tunnel engine written from scratch: own WireGuard, TUN adapter, TCP stack, DoH resolver
  and TLS fragmenter. 2.0 adds SOCKS5 / HTTP CONNECT / VLESS outbounds with failover, IPv6 and a
  fail-closed kill switch. Replaces sing-box inside NestOfNET.</p>
  <p><a href="https://github.com/Edipcm-hash/cable-engine">Repository</a> · <a href="https://github.com/Edipcm-hash/cable-engine#readme">Docs</a></p>
</td>
<td width="50%" valign="top">
  <a href="https://github.com/Edipcm-hash/NestOfNET"><img src="assets/cards/nestofnet.png" alt="NestOfNET" width="100%"></a>
  <h3>NestOfNET</h3>
  <p><b>C# · WPF · Windows service</b><br>
  Split tunnel for Windows: Discord, the browser and the apps you pick share one tunnel; everything
  else keeps the real line. Profiles and schedules, a kill switch, an aurora UI — powered by Cable
  Engine.</p>
  <p><a href="https://github.com/Edipcm-hash/NestOfNET">Repository</a> · <a href="https://github.com/Edipcm-hash/NestOfNET/releases/latest">Download</a></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
  <a href="https://github.com/Edipcm-hash/stonefish"><img src="assets/cards/stonefish.png" alt="Stonefish" width="100%"></a>
  <h3>Stonefish</h3>
  <p><b>Rust · CUDA · zero dependencies</b><br>
  A language model written from scratch: hand-written autograd, byte-level BPE, its own CUDA loader.
  222M parameters trained on 2.05B tokens, 10,772 tok/s on one RTX 5070, 75 tests.</p>
  <p><a href="https://github.com/Edipcm-hash/stonefish">Repository</a> · <a href="https://github.com/Edipcm-hash/stonefish#readme">Docs</a></p>
</td>
<td width="50%" valign="top">
  <a href="https://github.com/Edipcm-hash/sable"><img src="assets/cards/sable.png" alt="Sable" width="100%"></a>
  <h3>Sable</h3>
  <p><b>Rust · hybrid post-quantum · alpha</b><br>
  File encryption built from hybrid post-quantum primitives: X25519 + ML-KEM-768, AES-256-GCM
  chunks, optional Ed25519 + ML-DSA-65 signatures. <b>Alpha, not audited</b> — not for real secrets yet.</p>
  <p><a href="https://github.com/Edipcm-hash/sable">Repository</a> · <a href="https://github.com/Edipcm-hash/sable#readme">Docs</a></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
  <a href="https://github.com/Edipcm-hash/digcastle"><img src="assets/cards/digcastle.png" alt="DigCastle" width="100%"></a>
  <h3>DigCastle</h3>
  <p><b>Rust · Windows / macOS / Linux</b><br>
  A local-first post-quantum file vault and a read-only system security auditor. Hybrid X25519 +
  ML-KEM-768, Argon2id, locked memory buffers. No cloud, no account, no telemetry.</p>
  <p><a href="https://github.com/Edipcm-hash/digcastle">Repository</a> · <a href="https://github.com/Edipcm-hash/digcastle/releases/latest">Download</a></p>
</td>
<td width="50%" valign="top">
  <a href="https://github.com/Edipcm-hash/wlan-mask"><img src="assets/cards/wlan-mask.png" alt="W-Lan//Mask" width="100%"></a>
  <h3>W-Lan//Mask</h3>
  <p><b>Kotlin · Android 8+ · GPL-3.0</b><br>
  A privacy tunnel that runs on the phone, no root: on-device DPI evasion by splitting the TLS
  ClientHello, encrypted DNS, ad blocking at the DNS layer and a per-flow UDP relay. No server,
  no telemetry.</p>
  <p><a href="https://github.com/Edipcm-hash/wlan-mask">Repository</a> · <a href="https://github.com/Edipcm-hash/wlan-mask/releases/latest">Download APK</a></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
  <a href="https://github.com/Edipcm-hash/wyrm-os"><img src="assets/cards/wyrm-os.png" alt="WYRM OS" width="100%"></a>
  <h3>WYRM OS</h3>
  <p><b>JavaScript · offline · Android + Windows</b><br>
  An offline hacker simulation about story, choice and consequence: 9 operations, 60 storylets, a
  court, crews and district control. No network request, no accounts, no permissions.</p>
  <p><a href="https://github.com/Edipcm-hash/wyrm-os">Repository</a> · <a href="https://github.com/Edipcm-hash/wyrm-os/releases/latest">Download</a></p>
</td>
<td width="50%" valign="top">
  <h3 align="left">Before these</h3>
  <p><b>WarpCord</b> and <b>NetCord</b> were the predecessors: one tunneled Discord only, the other
  only the default browser. They merged into NestOfNET in 2026 and are kept for the record.</p>
  <p><a href="https://github.com/Edipcm-hash/warpcord">WarpCord</a> · <a href="https://github.com/Edipcm-hash/netcord">NetCord</a></p>
  <h3 align="left">Elsewhere</h3>
  <p>No social media. Open an issue — I read them.</p>
</td>
</tr>
</table>

---

## Toolbox

![C#](https://img.shields.io/badge/C%23-512BD4?style=for-the-badge&logo=dotnet&logoColor=white)
![Rust](https://img.shields.io/badge/Rust-000000?style=for-the-badge&logo=rust&logoColor=white)
![Kotlin](https://img.shields.io/badge/Kotlin-7F52FF?style=for-the-badge&logo=kotlin&logoColor=white)
![CUDA](https://img.shields.io/badge/CUDA-76B900?style=for-the-badge&logo=nvidia&logoColor=white)
![PowerShell](https://img.shields.io/badge/PowerShell-5391FE?style=for-the-badge&logo=powershell&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

## How I work

- **Read the output.** A green check mark is not evidence; the printed number is.
- **Measure before optimising.** My guess about where the time goes is wrong often enough.
- **Fewer dependencies is a good thing.** Every one is code you did not write, cannot fix, and
  will still be debugging years later.
- **"It works on my machine" is not a claim, it is an apology.**

## Now

- `bf16` and gradient checkpointing — a ~400M model on the same 12 GB card.
- A from-scratch Turkish language model, with a browser demo.
- Reading more source code than I write.

---

<p align="center">
  <a href="ABOUT.md">The long version of this page</a> ·
  <a href="https://github.com/Edipcm-hash?tab=repositories">All repositories</a> ·
  <a href="https://github.com/Edipcm-hash/Edipcm-hash/issues">Say something</a>
</p>
