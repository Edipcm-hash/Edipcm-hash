**Türkçe** · [English](README.md)

# Edip

Kod yazıyorum. Çoğunlukla alttaki katmanlarda kalıyorum, çünkü orada ne olup bittiğini
anlayabiliyorum.

`İzmir, Türkiye` · on dört yıl · bilgisayar mühendisliği diploması yok · bootcamp yok

---

Yıllarca ilerlemeyi "çalışıyor" diye ölçtüm. Sonra çalışmanın tek başına bir şey
söylemediğini fark ettim: asıl soru ne kadar iyi çalıştığı. Bunu öğrenmek zaman aldı ve
hâlâ ara sıra unutuyorum.

Artık iki tür programcı olduğuna inanmıyorum. Kendi adıma söyleyebileceğim şu: anlamadığım
bir katmanın üstüne bir şey koymak beni rahatsız ediyor. Ya kaynağını okuyorum ya da o
katmanı kaldırıp yerine koyuyorum. İkisi de her zaman iyi fikir olmuyor.

## Projeler

Altısı da aynı rahatsızlıktan çıktı: ortada, arkasına saklanılacak bir katman kalmasın.

| Proje | Ne yapıyor | Diller |
|---|---|---|
| [WYRM OS](https://github.com/Edipcm-hash/wyrm-os) | Hikâye, seçim ve sonuç üzerine çevrimdışı hacker simülasyonu | JavaScript, HTML/CSS |
| [Stonefish](https://github.com/Edipcm-hash/stonefish) | Sıfırdan yazılmış dil modeli, bağımlılıksız | Rust, CUDA |
| [WarpCord](https://github.com/Edipcm-hash/warpcord) | Yalnızca Discord trafiğini tüneller | C#, PowerShell, Kotlin |
| [NestOfNET](https://github.com/Edipcm-hash/NestOfNET) | WarpCord + NetCord, tek tünelde birleşik | C#, PowerShell |
| [Cable Engine](https://github.com/Edipcm-hash/cable-engine) | Sıfırdan yazılmış Windows tünel motoru: WireGuard, TUN, TCP yığını, DNS ve TLS parçalayıcı | C# |
| [netcord](https://github.com/Edipcm-hash/netcord) | Yalnızca varsayılan tarayıcıyı tüneller | C#, PowerShell |

### Stonefish — sıfırdan bir dil modeli

222 milyon parametre, 2,05 milyar token, sıfır bağımlılık. `cargo tree` tek satır
döndürüyor.

```console
$ cargo tree
stonefish_ai v1.0.0
```

Elle yazılmış autograd, byte-level BPE, RoPE/RMSNorm/SwiGLU; CUDA sürücüsü işletim
sisteminin kendi yükleyicisiyle açılıyor. Beş ay sürdü ve çoğu zaman ne yaptığımı tam
bilmiyordum — bir sonraki adımı deneyerek buldum.

Geriye kalan ölçüm: held-out veride **BPC 0.6064** (rastgele taban 2.909), aynı ağırlıklarla
PyTorch'a karşı **1.8e-05** fark, tek bir RTX 5070'de **10.772 tok/s**, 75 test. Model bir
asistan değil; metni sürdürüyor ve uyduruyor. Bunu ilk ekranda yazdım ki kimse sonradan
hayal kırıklığına uğramasın.

### WarpCord — tek uygulama için tünel

Yaşadığım yerde Discord engelli. Herkesin cevabı bütün makineyi başka bir ülkeden geçiren
bir VPN; ben yalnızca o uygulamanın trafiğini çıkarmak istedim, gerisi normal hattında
kalsın diye.

İki motor var ve hangisinin çalıştığı ölçümle seçiliyor: hat Cloudflare WARP'ı taşıyorsa
WARP, taşımıyorsa TLS kaydı parçalama. Aynı istekte Superonline'da: doğrudan **>20 sn**,
saf parçalama **141 ms**, WARP **3000 ms**, DPI yolu **84 ms**.

Bu tablo benim ölçümüm; başka bir hatta başka bir sayı çıkabilir. Kodun geri kalanı — beş
dakikada bir onaran koruyucu, UAC, zehirli DNS kontrolü — o tablonun benim kontrolümde
olmayan makinelerde de tutması için var.

### NestOfNET — hepsini taşıyan tek tünel

WarpCord ve NetCord aynı işi iki kere yapıyordu ve birlikte çalışamıyorlardı; ikisini tek
kapsam modelinde birleştirdim. Discord, tarayıcı ve eklediğin uygulamalar tek tünelden
geçiyor, geri kalan normal hatta kalıyor.

Asıl iş arayüz değildi: PowerShell yığınını derlenmiş bir C# gözcüye çevirmek. Durum
300–900 ms yerine 5 ms'nin altında geliyor, UAC her işlemde değil bir kere soruluyor,
ölen motor iki saniye içinde ayağa kalkıyor. Motor testi 72/72, arayüz 29/29 — ama bunlar
benim makinemde aldığım sonuçlar.

### netcord — sadece tarayıcı meselesi

Ailenin en küçüğü: yalnızca varsayılan tarayıcıyı tüneller, tek tık, sistem geneli
yönlendirme yok. Bazen ihtiyacın olan tek şey çalışan bir sekme.


### WYRM OS — çevrimdışı hacker simülasyonu

Kurgusal bir işletim sistemi gibi açılıyor, masaüstüne bırakıyor ve hayali şirketlere karşı
sözleşmeler veriyor. Tek bir ağ isteği yapmıyor: hesap yok, telemetri yok, izin yok.

v6 sonuç üzerine kurulu: her biri üç yaklaşımlı dokuz operasyon, altmış storylet, bölge
kontrolü, ekip ataması, mahkeme sistemi ve hikâyede üç dallanma noktası. Android APK 300 KB;
Windows sürümü Electron.

![WYRM OS](https://raw.githubusercontent.com/Edipcm-hash/wyrm-os/main/docs/screenshots/ops-v6.png)

[Depo](https://github.com/Edipcm-hash/wyrm-os) ·
[Sürüm](https://github.com/Edipcm-hash/wyrm-os/releases/latest) ·
`Android` · `Windows`

## Diller

Satır sayısı yetenek ölçüsü değil; sadece son bir yılda nerede zaman geçirdiğimi gösteriyor.

| Dil | Nerede kullandım | Yaklaşık |
|---|---|---|
| **C#** | NestOfNET motoru, WarpCord/NetCord arayüzleri | 27.000 satır |
| **Rust** | Stonefish — autograd, transformer, tokenizer | 12.800 satır |
| **PowerShell** | Kurulum, gözcü, tanılama betikleri | 10.300 satır |
| **Kotlin** | WarpCord Android uygulaması | 4.500 satır |
| **Python** | Ölçüm ve denetim araçları (ürün kodu değil) | 3.700 satır |
| **XAML** | WPF arayüzleri | 3.500 satır |
| **CUDA** | Stonefish çekirdekleri | 700 satır |

Bunlar son bir yılın sayıları. Daha önce **C, C++, Ruby, Swift, JavaScript, Java, Go ve
PHP** ile de çalıştım; her birinde ne kadar derin olduğum sorulursa dürüst cevap "işi
bitirecek kadar" olur.

Kendimi en rahat hissettiğim üçlü **C#, Rust ve PowerShell**. Bunu "uzmanım" diye
yazmıyorum; o üçünde başkasının okuyabileceği kod bıraktığımı düşünüyorum, o kadar.

İflah olmaz bir Linux kullanıcısıyım — buna rağmen son bir yıl Windows'un ağ katmanında
geçti. Sanırım ikisi birbirini açıklıyor.

## Henüz bilmediklerim

- **Matematik.** Lineer cebiri hâlâ kitaptan çalışıyorum; türevleri kodda doğruluyorum,
  kafamdan değil.
- **CUDA.** Tek proje için öğrendim. Çekirdek yazabiliyorum, ama performans sezgim zayıf —
  ölçmeden tahmin etmiyorum.
- **Kotlin ve Android.** WarpCord Android benim için yeni bir alandı; hâlâ her ekranda
  bir şey öğreniyorum.
- **Ölçek.** Yazdığım hiçbir şey aynı anda bin kullanıcıya hizmet etmedi. Bu konuda
  söyleyeceğim her şey tahmin olur.
- **Dağıtım ve süreç.** CI, imzalama, sürüm yönetimi — en çok hata yaptığım yer burası.

## Nasıl çalışırım

- **Çıktıyı oku.** Yeşil tik kanıt değildir; basılan sayıdır.
- **Optimize etmeden önce ölç.** Zamanın nereye gittiğine dair tahminim sık sık yanılır.
- **Az bağımlılık iyi bir şey.** Her biri yazmadığın, düzeltemediğin ve yıllar sonra hâlâ
  debug ettiğin koddur.
- **"Benim makinemde çalışıyor" bir iddia değil, bir özürdür.**

## Şu sıralar

- `bf16` ve gradient checkpointing — aynı 12 GB kartta ~400M model.
- Sıfırdan bir Türkçe dil modeli, tarayıcı demosuyla.
- Yazdığımdan çok kaynak kodu okuyorum.

## Başka yerde

📍 İzmir, Türkiye — sosyal medyada yokum. Ulaşmak istersen bir issue aç; okurum.
