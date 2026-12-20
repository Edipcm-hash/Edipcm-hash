<div align="center">
  <img src="assets/hero-tr.gif" alt="Edip — tüneller, motorlar, dil modelleri, kasalar, dünyalar" width="100%">
</div>

<p align="center">
  <b>Türkçe</b> · <a href="README.md">English</a> · <a href="HAKKIMDA.md">uzun anlatım</a>
</p>

<h3 align="center">Bağımlı olduğum katmanları kendim yazıyorum — soketten yukarı.</h3>

<p align="center">
  <code>İzmir, Türkiye</code> · <code>C#</code> · <code>Rust</code> · <code>Kotlin</code> · <code>CUDA</code>
</p>

Ben **Edip**. Tüneller, motorlar, dil modelleri ve küçük dünyalar yazıyorum: hep sıfırdan, az
bağımlılıkla, ölçülmüş sayılarla, kaynağını okuyamadığım bir katman bırakmadan. Aşağıdakilerin
hepsi benim — tel formatından pencereye kadar.

<div align="center">
  <img src="assets/terminal.gif" alt="terminal: cargo tree, cable.exe --selftest, cargo test" width="620">
</div>

---

## Projeler

<table>
<tr>
<td width="50%" valign="top">
  <a href="https://github.com/Edipcm-hash/cable-engine"><img src="assets/cards/cable-engine.png" alt="Cable Engine" width="100%"></a>
  <h3>Cable Engine</h3>
  <p><b>C# · MIT · v2.0.0</b><br>
  Sıfırdan yazılmış Windows tünel motoru: kendi WireGuard'ı, TUN adaptörü, TCP yığını, DoH
  çözümleyicisi ve TLS parçalayıcısı. 2.0 ile SOCKS5 / HTTP CONNECT / VLESS çıkışları, yedek
  zinciri, IPv6 ve fail-closed kill switch. NestOfNET içinde sing-box'ın yerini alır.</p>
  <p><a href="https://github.com/Edipcm-hash/cable-engine">Depo</a> · <a href="https://github.com/Edipcm-hash/cable-engine/blob/main/docs/KULLANIM.md">Kılavuz</a></p>
</td>
<td width="50%" valign="top">
  <a href="https://github.com/Edipcm-hash/NestOfNET"><img src="assets/cards/nestofnet.png" alt="NestOfNET" width="100%"></a>
  <h3>NestOfNET</h3>
  <p><b>C# · WPF · Windows servisi</b><br>
  Windows için bölünmüş tünel: Discord, tarayıcı ve seçtiğin uygulamalar tek tüneli paylaşır;
  geri kalan her şey gerçek hatta kalır. Profiller ve zamanlamalar, kill switch, aurora arayüzü —
  motor Cable Engine.</p>
  <p><a href="https://github.com/Edipcm-hash/NestOfNET">Depo</a> · <a href="https://github.com/Edipcm-hash/NestOfNET/releases/latest">İndir</a></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
  <a href="https://github.com/Edipcm-hash/stonefish"><img src="assets/cards/stonefish.png" alt="Stonefish" width="100%"></a>
  <h3>Stonefish</h3>
  <p><b>Rust · CUDA · sıfır bağımlılık</b><br>
  Sıfırdan yazılmış dil modeli: elle yazılmış autograd, byte-level BPE, kendi CUDA yükleyicisi.
  222 milyon parametre, 2,05 milyar token, tek RTX 5070'te 10.772 tok/s, 75 test.</p>
  <p><a href="https://github.com/Edipcm-hash/stonefish">Depo</a> · <a href="https://github.com/Edipcm-hash/stonefish/blob/main/README-Tr.md">Belgeler</a></p>
</td>
<td width="50%" valign="top">
  <a href="https://github.com/Edipcm-hash/sable"><img src="assets/cards/sable.png" alt="Sable" width="100%"></a>
  <h3>Sable</h3>
  <p><b>Rust · hibrit post-kuantum · alfa</b><br>
  Hibrit post-kuantum ilkellerle dosya şifreleme: X25519 + ML-KEM-768, AES-256-GCM parçalar,
  isteğe bağlı Ed25519 + ML-DSA-65 imza. <b>Alfa, denetlenmedi</b> — gerçek sırlar için henüz
  kullanma.</p>
  <p><a href="https://github.com/Edipcm-hash/sable">Depo</a> · <a href="https://github.com/Edipcm-hash/sable/blob/main/README.tr.md">Belgeler</a></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
  <a href="https://github.com/Edipcm-hash/digcastle"><img src="assets/cards/digcastle.png" alt="DigCastle" width="100%"></a>
  <h3>DigCastle</h3>
  <p><b>Rust · Windows / macOS / Linux</b><br>
  Yerel-öncelikli post-kuantum dosya kasası ve salt-okunur sistem güvenlik denetleyicisi. Hibrit
  X25519 + ML-KEM-768, Argon2id, kilitli bellek tamponları. Bulut yok, hesap yok, telemetri yok.</p>
  <p><a href="https://github.com/Edipcm-hash/digcastle">Depo</a> · <a href="https://github.com/Edipcm-hash/digcastle/releases/latest">İndir</a></p>
</td>
<td width="50%" valign="top">
  <a href="https://github.com/Edipcm-hash/wlan-mask"><img src="assets/cards/wlan-mask.png" alt="W-Lan//Mask" width="100%"></a>
  <h3>W-Lan//Mask</h3>
  <p><b>Kotlin · Android 8+ · GPL-3.0</b><br>
  Telefonda çalışan gizlilik tüneli, root yok: TLS ClientHello'yu bölerek cihazda DPI atlatma,
  şifreli DNS, DNS katmanında reklam engelleme ve akış başına UDP relay. Sunucu yok, telemetri
  yok.</p>
  <p><a href="https://github.com/Edipcm-hash/wlan-mask">Depo</a> · <a href="https://github.com/Edipcm-hash/wlan-mask/releases/latest">APK indir</a></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
  <a href="https://github.com/Edipcm-hash/wyrm-os"><img src="assets/cards/wyrm-os.png" alt="WYRM OS" width="100%"></a>
  <h3>WYRM OS</h3>
  <p><b>JavaScript · çevrimdışı · Android + Windows</b><br>
  Hikâye, seçim ve sonuç üzerine çevrimdışı hacker simülasyonu: 9 operasyon, 60 storylet, mahkeme,
  ekipler ve bölge kontrolü. Ağ isteği yok, hesap yok, izin yok.</p>
  <p><a href="https://github.com/Edipcm-hash/wyrm-os">Depo</a> · <a href="https://github.com/Edipcm-hash/wyrm-os/releases/latest">İndir</a></p>
</td>
<td width="50%" valign="top">
  <h3 align="left">Bunlardan önce</h3>
  <p><b>WarpCord</b> ve <b>NetCord</b> önceki projelerdi: biri yalnız Discord'u, diğeri yalnız
  varsayılan tarayıcıyı tünellerdi. 2026'da NestOfNET'te birleştiler; kayıt için duruyorlar.</p>
  <p><a href="https://github.com/Edipcm-hash/warpcord">WarpCord</a> · <a href="https://github.com/Edipcm-hash/netcord">NetCord</a></p>
  <h3 align="left">Başka yerde</h3>
  <p>Sosyal medyada yokum. Bir şey soracaksan issue aç — okurum.</p>
</td>
</tr>
</table>

---

## Araç kutusu

![C#](https://img.shields.io/badge/C%23-512BD4?style=for-the-badge&logo=dotnet&logoColor=white)
![Rust](https://img.shields.io/badge/Rust-000000?style=for-the-badge&logo=rust&logoColor=white)
![Kotlin](https://img.shields.io/badge/Kotlin-7F52FF?style=for-the-badge&logo=kotlin&logoColor=white)
![CUDA](https://img.shields.io/badge/CUDA-76B900?style=for-the-badge&logo=nvidia&logoColor=white)
![PowerShell](https://img.shields.io/badge/PowerShell-5391FE?style=for-the-badge&logo=powershell&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

## Nasıl çalışırım

- **Çıktıyı oku.** Yeşil tik kanıt değildir; yazdırılan sayıdır.
- **Optimize etmeden önce ölç.** Zamanın nereye gittiğine dair tahminim yeterince sık yanılır.
- **Az bağımlılık iyidir.** Her biri yazmadığın, düzeltemediğin ve yıllar sonra hâlâ hata
  ayıkladığın koddur.
- **"Benim makinemde çalışıyor" bir iddia değil, bir özürdür.**

## Şimdi

- `bf16` ve gradient checkpointing — aynı 12 GB'lık kartta ~400M model.
- Sıfırdan Türkçe dil modeli, tarayıcı demosuyla.
- Yazdığımdan çok kaynak kod okuyorum.

---

<p align="center">
  <a href="HAKKIMDA.md">Bu sayfanın uzun hâli</a> ·
  <a href="https://github.com/Edipcm-hash?tab=repositories">Tüm depolar</a> ·
  <a href="https://github.com/Edipcm-hash/Edipcm-hash/issues">Bir şey söyle</a>
</p>
