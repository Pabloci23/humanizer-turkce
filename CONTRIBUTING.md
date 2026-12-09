# Katkı

Tüm kurallar [SKILL.md](SKILL.md) içinde. Skill'in okuduğu tek dosya bu ve `check.py` kalıpları buradan alır. Daha iyi yapmak için kod değiştirmen gerekmez.

## Üç kolay katkı

1. **Yeni yapay zekâ izi.** İfadeyi "Türkçe yapay zekâ izleri, silinecekler" altındaki doğru maddeye ekle. Kalıplar ve çeviri İngilizce düz tırnak ("…") içinde, sözcükler virgülle ayrılmış yazılır. Böylece `check.py` otomatik yakalar. Kalıbı kökle yaz, ek almış hâliyle değil. Dikkat: fiil kökünün son ünlüsü şimdiki zamanda değişir (oyna → oynuyor, adresle → adresliyor), bu yüzden "oyn" ve "adresl" gibi kes.
2. **Daha iyi örnek.** [ornekler.md](ornekler.md) dosyasına önce/sonra çifti ekle. Metin gerçek, anonim ve düzgün Türkçe olmalı. `test_check.py` "Önce" satırında iz bulunmasını, "Sonra" satırında bulunmamasını ister.
3. **Yanlış alarm.** `check.py` gayet iyi bir Türkçe cümleyi işaretlerse cümleyle birlikte issue aç, kuralı kaldıralım ya da daraltalım.

## Pull request öncesi

```bash
python3 test_check.py
```

Kuralları kısa tut. Üç satır açıklama isteyen bir kural muhtemelen buraya ait değil. Eşleşme sözcük başından yapılır; bu yüzden "sağlam" gibi "sağlamak" ile çakışan kökleri listeye koyma.

## İstenenler

- Ana dili Türkçe olanlardan liste incelemesi: yapay zekâ izi sayılan ama herkesin kullandığı bir şey var mı, kaçan bir şey var mı?
- Daha fazla register: dilekçe, bülten, ürün metni, kamu dili
- BT dışı alanlardan örnekler
- Claude Code dışındaki ajanlar için destek
