**Türkçe** · [English](README.md)

# Edip

**Ben alttaki katmanı yazarım.**

Sonucun kusursuz olması gerektiğinde Rust ve CUDA; görünmez olması gerektiğinde C# ve
Windows'un içi.

`İzmir, Türkiye` · on dört yıllık kod, bilgisayar mühendisliği diploması yok, bootcamp yok

---

İki tür programcı vardır: soyutlamaya güvenenler ve gece yarısı onun kaynağını okuyanlar.
Ben ikincisiyim. Bana beş aylık projelere mal oldu.

Yıllarca ilerlemeyi *"çalışıyor"* diye ölçtüm. Yazılım hakkında söyleyebileceğin en sıkıcı
cümle bu. İlginç olanlar bir sayıyla başlıyor.

## Aynı problem, iki kere

Son bir yılın çoğunu iki proje yedi ve yüzeyde hiçbir ortak noktaları yok: biri dil modeli
eğitiyor, diğeri bir sohbet uygulamasını düşman bir ağdan geçiriyor.

Aslında aynı problem. Bir sistemin arkasına saklanacak hiçbir şeyi olmayan hâlini
istiyorum — anlamanın yerine geçen bir framework, rotanın yerine geçen bir VPS, bozulduğunda
açamadığım bir katman yok.

## Seçilmiş işler

### [Stonefish](https://github.com/Edipcm-hash/stonefish) — bağımlılık ağacı boş bir dil modeli

222.331.904 parametre. 2.047.457.313 eğitim token'ı. Sıfır bağımlılık.

```console
$ cargo tree
stonefish_ai v1.0.0
```

Bütün ağaç bu. PyTorch yok, `candle` yok, `cudarc` yok — CUDA sürücüsünü işletim sisteminin
kendi yükleyicisiyle çalışma anında yüklüyorum, çünkü framework'lerin benim yerime ne
yaptığını bilmek istedim. Elle yazılmış autograd, byte-level BPE, RoPE/RMSNorm/SwiGLU. Beş
ay: 10.328 satır Rust, 711 satır CUDA, 1.415 satır FFI.

Bu bir asistan değil. İngilizce metni sürdürür ve uydurma bilgileri akıcı biçimde yazar;
bunu ilk ekranda söylemek işin parçasıydı. Savunabildiğim şey ölçüm: held-out veride
**BPC 0.6064** (rastgele taban 2.909), aynı ağırlık ve batch'lerle PyTorch'a karşı
**1.8e-05** fark, tek bir RTX 5070'de **10.772 tok/s**, 75 test — 32'si sayısal gradyan
kontrolü.

[English](https://github.com/Edipcm-hash/stonefish/blob/main/README-Eng.md) ·
[Türkçe](https://github.com/Edipcm-hash/stonefish/blob/main/README-Tr.md)

### [WarpCord](https://github.com/Edipcm-hash/warpcord) — tek kelime bilen bir tünel

Yaşadığım yerde Discord engelli: DNS zehirleme artı SNI filtreleme. Herkesin cevabı bütün
makineyi başka bir ülkeden geçiren bir VPN. Ben tersini istedim — tek uygulama, tek hedef,
geri kalan her şey dokunulmamış.

İki motor, inançla değil ölçümle seçiliyor. Hat Cloudflare'in tünelini taşıyorsa **WARP**;
WARP'ın kendisi filtreleniyorsa **TLS kaydı parçalama**, çünkü DPI, tek bir kayıtta hiç
görünmeyen bir hostname'i okuyamaz. VPS yok, hesap yok, ikinci modda sürücü yok.

Aynı istekte Superonline'da: doğrudan **>20 sn**, saf parçalama **141 ms**, WARP
**3000 ms**, DPI yolu **84 ms**. Proje bu tablo. Geri kalan her şey — beş dakikada bir
onaran koruyucu, UAC dansı, zehirli DNS tespiti — bu tablonun kontrolümde olmayan bir
makinede de doğru olması için var.

### [NestOfNET](https://github.com/Edipcm-hash/NestOfNET) — hepsini taşıyan tek tünel

WarpCord ve netcord aynı problemi iki kere çözdü ve birlikte çalışamadı; ben de ikisini tek
kapsam modelinde birleştirdim: Discord, varsayılan tarayıcı ve eklediğin ne varsa tek
tünelden geçer, geri kalan normal hatta kalır.

İlginç olan kısım arayüz değil. **NestCore**: bir yığın PowerShell'in yerine geçen derlenmiş
C# gözcü — 300–900 ms yerine 5 ms'nin altında durum, her işlemde değil bir kere UAC, ölen
motoru iki saniyede ayağa kaldıran bir gözcü ve arkasında beş dakikalık bir koruyucu. Motor
self-test **72/72**, arayüz **29/29** — ve `sing-box`'i kasten öldürdüğümde tünel saniye
dolmadan geri geldi, olay da log'a yazıldı.

### [netcord](https://github.com/Edipcm-hash/netcord) — sadece tarayıcı meselesi

Ailenin en küçüğü: yalnızca varsayılan tarayıcıyı tüneller, tek tık, sistem geneli
yönlendirme yok. Çünkü bazen ihtiyacın olan tek şey çalışan bir sekme.

## Yapmadıklarım

- Sayısı olmayan demo yayınlamam.
- Şartnameyi okumamak için bağımlılık eklemem.
- Bir kez çalıştı diye bir şeye "production-ready" demem.
- Sınırı üçüncü sayfada saklayan README yazmam.

## Nasıl çalışırım

- **Çıktıyı oku.** Yeşil tik kanıt değildir; basılan sayıdır.
- **Optimize etmeden önce ölç.** Zamanın nereye gittiğine dair tahminim şaşırtıcı sıklıkta
  yanılır.
- **Az bağımlılık bir özelliktir.** Eklediğin her biri yazmadığın, düzeltemediğin ve beş yıl
  sonra hâlâ debug ettiğin koddur.
- **"Benim makinemde çalışıyor" bir iddia değil, bir özürdür.**

## Şu sıralar

- `bf16` ve gradient checkpointing — aynı 12 GB kartta ~400M modelin dürüst yolu.
- Sıfırdan bir Türkçe dil modeli, tarayıcı demosuyla.
- Yazdığımdan çok kaynak kodu okuyorum. Hâlâ öğrenmenin en hızlı yolu.

## Başka yerde

📍 İzmir, Türkiye — sosyal medyada yokum. Bana ulaşmak istersen bir issue aç; okurum.
