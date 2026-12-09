<p align="center"><img src="assets/banner.svg" alt="humanizer-turkce" width="100%"></p>

<p align="center">
  <a href="LICENSE"><img alt="MIT" src="https://img.shields.io/badge/lisans-MIT-3ddc97?style=flat-square"></a>
  <img alt="Claude Code skill" src="https://img.shields.io/badge/Claude%20Code-skill-ff5470?style=flat-square">
  <img alt="Türkçe" src="https://img.shields.io/badge/dil-T%C3%BCrk%C3%A7e-e30a17?style=flat-square">
  <a href="CONTRIBUTING.md"><img alt="Katkı" src="https://img.shields.io/badge/katk%C4%B1-a%C3%A7%C4%B1k-8294b8?style=flat-square"></a>
</p>

**Yapay zekâ Türkçeyi broşür gibi yazar. Bu skill, metni bir insanın yazdığı gibi okunur hâle getirir.**

Şu cümleleri tanırsın: "dikkat çekmek gerekir ki", "kesintisiz ve sağlam bir deneyim", "günümüzün hızla değişen dünyasında". Dilbilgisi doğru, ama herkes bir makinenin yazdığını anlıyor. `humanizer-turkce`, Claude'a bu izleri yakalamayı ve metni senin söyleyeceğin biçime çevirmeyi öğretir. Short version: a Claude Code skill (plus a tiny checker) that rewrites AI-sounding Turkish into natural Turkish.

## Önce ve sonra

<p align="center"><img src="assets/once-sonra.svg" alt="Önce: yapay zekâ dili. Sonra: doğal Türkçe." width="100%"></p>

Daha fazla örnek [ornekler.md](ornekler.md) dosyasında.

## Ne yapar

- **Türkçe yapay zekâ izlerini yakalar.** Klişe kalıplar, şişirilmiş sözcükler, "sadece X değil, aynı zamanda Y", duraklama yerine uzun tire, İngilizceden çeviri deyimler (calques).
- **Üç register'ı ayırır.** Resmî (siz, "Sayın …"), samimi (sohbet, Teams) ve web metni. Sen/siz kararını sana bırakır, metin içinde karıştırmaz.
- **İngilizce alışkanlıkları düzeltir.** Title Case başlık yok, Türkçe karakterler korunur, kesme işareti ve tırnak kuralları bozulmaz.
- **Ek olarak çalışır.** [humanizer](https://github.com/blader/humanizer) üzerine kurulur, yalnızca Türkçeye özgü olanı ekler.

## Kurulum

Önce [humanizer](https://github.com/blader/humanizer), sonra bunu kur:

```bash
git clone https://github.com/mertc23/humanizer-turkce ~/.claude/skills/humanizer-turkce
```

Claude Code'u yeniden başlat. Skill, Türkçe bir metni yeniden yazdırmak istediğinde devreye girer; `/humanizer-turkce` ile de çağırabilirsin.

```text
Bu e-postayı insan yazmış gibi yeniden yaz, resmî olsun: …
```

## Bir metni kendin kontrol et

`check.py` bağımlılığı olmayan küçük bir kontrol aracı. Kuralları doğrudan [SKILL.md](SKILL.md)'den okur ve yapay zekâ gibi duran satırları gösterir. Türkçe büyük/küçük harf (İ/ı) ve ekleri (kesintisizce, optimize edin) hesaba katar.

```bash
echo "Dikkat çekmek gerekir ki bu, kesintisiz bir çözüm." | python3 check.py
```

```text
satır 1: dikkat çekmek gerekir ki
satır 1: kesintisiz
2 bulgu
```

Bir şey bulursa çıkış kodu 1 olur, yani metin hattında (pipeline) kullanılabilir.

## Daha iyi yap

Kurallar tek bir markdown dosyasında. Kod yazmadan geliştirebilirsin:

1. Bıktığın bir kalıbı [SKILL.md](SKILL.md)'ye ekle.
2. [ornekler.md](ornekler.md)'ye bir önce/sonra örneği ekle.
3. `python3 test_check.py` çalıştır ve pull request gönder.

Ayrıntılar [CONTRIBUTING.md](CONTRIBUTING.md) içinde. Özellikle istenen: ana dili Türkçe olanlardan liste incelemesi, daha fazla register, BT dışı örnekler.

## Dosyalar

| Dosya | İçerik |
|---|---|
| [SKILL.md](SKILL.md) | Skill'in kendisi ve tüm kurallar |
| [check.py](check.py) | Metindeki yapay zekâ izlerini bulan kontrol aracı |
| [test_check.py](test_check.py) | Kontrol aracının testleri (örnekleri de doğrular) |
| [ornekler.md](ornekler.md) | Önce/sonra örnekleri |
| [assets/](assets) | README'deki görseller |

## Lisans ve teşekkür

[MIT](LICENSE). Bu skill'in üzerine kurulduğu kalıpları sağlayan [blader/humanizer](https://github.com/blader/humanizer) projesine teşekkürler. Norveççe sürüm: [humanizer-norsk](https://github.com/mertc23/humanizer-norsk).
