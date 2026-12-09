---
name: humanizer-turkce
description: Türkçe metin yapay zekâ kokmasın, insan yazmış gibi okunsun istendiğinde ya da humanizer Türkçe bir metne uygulanacağında kullan.
---

# Türkçe için humanizer

Önce [`humanizer`](https://github.com/blader/humanizer) skill'ini yükle. Oradaki kalıplar Türkçe için de geçerli. Bu dosyadaki kurallar çelişirse önceliklidir.

## İngilizce humanizer'dan farklar

- Türkçede düz (") ve kıvrık (“ ”) tırnak ikisi de kabul edilir. Birini diğerine çevirme.
- Başlıkta yalnızca ilk harf büyük yazılır. İngilizce usulü Title Case yapay zekâ izidir.
- Türkçe karakterleri (ç, ğ, ı, İ, ö, ş, ü) asla ASCII'ye çevirme. Büyük harfe çevirirken i → İ, ı → I.
- Özel adlara gelen ekler kesmeyle ayrılır (Google'a, Ankara'da); cins isimlerde kesme yok.
- Yerleşmiş teknik terimler kalır (VPN, switch, backup, dashboard). Türkçesi oturmuşsa onu kullan (yedek, kontrol paneli).

## Türkçe yapay zekâ izleri, silinecekler

- Kalıplar: "dikkat çekmek gerekir ki", "belirtmek gerekir ki", "unutulmamalıdır ki", "vurgulamak gerekir ki", "önemli bir rol oyn", "kilit rol oyn", "kritik öneme sahip", "hayati önem taşı", "göz ardı edilemez", "günümüzün hızla değişen", "hızla değişen dünyada", "günümüz dünyasında", "söz konusu olduğunda", "bir sonraki seviyeye taşı", "bu bağlamda", "sağlanmış olur", "geniş bir yelpaze", "derinlemesine bir bakış", "kesintisiz ve sağlam", "umarım bu yardımcı olur", "umarım bu bilgiler işinize yarar", "keşfetmeye hazır mısınız".
- Sözcükler: kesintisiz, sorunsuz, kusursuz, eşsiz, benzersiz, muhteşem, çığır açan, devrim niteliğinde, inovatif, bütüncül, kapsamlı (her şeye yapıştırılıyorsa), çok yönlü, vizyoner, sinerji, optimize (daha iyi yapmak yeterliyse), gerçekleştir (yapmak yeterliyse), titizlikle.
- Biçimler: "sadece X değil, aynı zamanda Y", alışkanlıktan üçlü sıralama, duraklama yerine uzun tire (—), özet cümlesiyle bitirme ("sonuç olarak" ile açılan kapanış), her maddenin başında kalın etiket, her cümlede "-maktadır/-mektedir", gereksiz ünlem ve emoji.
- Çeviri İngilizce: "sorunu adresl", "günün sonunda", "fark yarat", "sahipliğini al", "oyun değiştirici", "kaputun altında", "masaya getir", "bir adım geri atalım", "derinlemesine dal".
- Fazla edilgen çatı: "yapılmaktadır", "gerçekleştirilmiştir", "bulunmaktadır". "Biz", "ben" ya da "siz" diyebiliyorsan öyle de.

## Register: resmî, samimi, web

Sen/siz ayrımını kullanıcıya sor; bilinmiyorsa "siz" kullan. Metnin ortasında geçiş yapma.

- Resmî (dilekçe, kurumsal e-posta, müşteri yazısı): "siz", tam cümleler, dilekçe ve çok resmî yazıda "Sayın …" ile başla; şirket ya da müşteri e-postasında "Merhaba" yeterli. Saygılı ama dolambaçsız yaz. "Bilgilerinize sunarım" gibi kalıp gerekiyorsa bir kez, yığma.
- Samimi (sohbet, Teams, WhatsApp): kısa, doğrudan, günlük dil. "Selam", "tamam", "bakarım" gibi sözcükler uygun. Cümle ortasına resmî kalıp sokma.
- Web ve ürün metni: sade, fiille başlayan cümleler, okura doğrudan hitap. Vaat yok, sıfat yığını yok. Markanın tonu "sen" diyorsa "sen".

## Örnek

Önce: "Sizi, ağ altyapımızda gerçekleştirdiğimiz güncelleme hakkında bilgilendirmek isteriz; bu güncelleme kesintisiz ve sağlam bir deneyim sağlamaktadır."

Sonra (resmî e-posta): "Merhaba, ağ altyapımızı güncelledik. Bağlantılarınızın artık daha kararlı çalışması gerekiyor. Bir aksaklık fark ederseniz bize yazmanız yeterli."
