# Türkçe metinler için notlar

> In English, for agents that do not read Turkish: this file is written in Turkish on purpose, by and for a native reader. It lists the habits of Turkish AI copy as they appear in Turkish (not translated English tells), describes what a natural Turkish LinkedIn post sounds like, and gives before/after pairs. "Önce" blocks are bad examples (Before, never reuse them); "Sonra" blocks are rewrites (After). Always run the lint with `--lang tr`.

Türkçe yapay zekâ metni çoğu zaman İngilizceden çevrilmiş gibi okunur. Kalıplar İngilizceden gelir, cümle kuruluşu da. Üstüne bir de resmî yazışma dili biner. Okur bunu ilk cümlede fark eder ve geçer. Bu dosya Türkçe sosyal medya metinlerinde gerçekten karşılaşılan alışkanlıkları anlatıyor; İngilizce listenin çevirisi değil.

SKILL.md'deki kurallar burada da geçerli: asıl söyleyeceğinizle başlayın, tek bir konu anlatın, uydurma hikâye ya da rakam kullanmayın, cümleler arasında uzun çizgi kullanmayın. Aşağıdakiler Türkçeye özgü olanlar.

## Yapay zekâ Türkçesinin alışkanlıkları

### 1. Resmî yazı dili

Önce:
```
Ekibimiz yeni özellikler üzerinde çalışmaktadır.
Ürünümüz binlerce kullanıcı tarafından tercih edilmektedir.
Bu gelişme sektörümüz için büyük önem taşımaktadır.
```

Sosyal medyada kimse böyle konuşmaz. Bu, basın bülteninin ya da resmî yazışmanın dili. Edilgen çatı ("tarafından tercih edilmektedir") kimin ne yaptığını da saklar.

Düzeltme: "-yor" ya da geniş zaman, etken çatı, belli bir özne. "Yeni özellikler üzerinde çalışıyoruz." Elinizde sayı varsa "binlerce" yerine sayıyı yazın: "Ürünümüzü 3.400 şirket kullanıyor."

Lint: `formal_suffix` (puan; metinde en az iki kez geçince).

### 2. Çeviri deyimler

Önce:
```
Günün sonunda önemli olan müşteri memnuniyeti.
Oyunun kurallarını değiştiren bir çözüm.
İşinizi bir üst seviyeye taşıyın.
Potansiyelinizi ortaya çıkarın.
Hadi gelin, bu konuya derinlemesine dalalım.
Hızla değişen dünyada markalar ayakta kalmak için...
Masaya ne getirdiğinize bakın.
Kutunun dışında düşünün.
```

Hepsi İngilizce bir kalıbın kelime kelime çevirisi. Türkçe okuyan biri bunları ya kötü çeviriden ya da yapay zekâdan tanır. İlk satırdaki deyim Türkçede gerçekten bir günün bitişini anlatır; "sonuçta" anlamında kullanılınca kulağa İngilizce gelir.

Düzeltme: kalıbı silin ve düz söyleyin. "İşinizi büyütün" demek yerine nasıl büyüyeceğini anlatın: "Siparişleri tek ekrandan takip edin, kargoya verilmeyenleri ilk sırada görün."

Lint: `stock_phrase` (engelleyen) ilk altı satırı yakalar. Son iki satır yargı işi.

### 3. Kimsenin söylemediğini çürütmek

Önce:
```
Bu sadece bir uygulama değil, aynı zamanda bir yaşam tarzı.
Mesele fiyat değil. Asıl mesele güven.
Bu bir son değil, yeni bir başlangıç.
Başarı bir sprint değil, maraton.
```

Kimsenin iddia etmediği bir fikri çürütür, asıl söylenecek şeyi de bir keşifmiş gibi sunar. İngilizcedeki "not X but Y" kalıbının Türkçesi ve en sık görülen yapay zekâ cümlesi.

Düzeltme: ne olduğunu kanıtıyla söyleyin. Karşıtlık ancak okurun gerçekten inandığı bir şeyi düzeltiyorsa ve kimin inandığını söyleyebiliyorsanız kalır.

Lint: `not_x_but_y` ilk iki satırı yakalar. Son iki satırdaki biçimi yakalamaz; okuyarak bulun.

### 4. Satış geçişleri

Önce:
```
İşte tam da bu noktada devreye biz giriyoruz.
İşte burada yapay zekâ devreye giriyor.
Peki bu sorunu nasıl çözebilirsiniz? Cevap çok basit.
```

Reklam metninin geçiş cümlesi. Okur bir satış cümlesinin geldiğini anlar ve kaydırır.

Düzeltme: geçişi silin, ne yaptığınızı söyleyin: "Uygulamamız faturayı okuyup siparişle eşleştiriyor."

Lint: `stock_phrase` ilk satırı yakalar. "Devreye giriyor" ve hazır cevaplı soru yargı işi.

### 5. Hemen cevaplanan soru

Önce:
```
Peki ama neden? Çünkü müşteriler hız istiyor.
Sonuç mu? Satışlar iki katına çıktı.
Sır ne mi? Tutarlılık.
```

Yazar yalnızca cevaplamak için soruyor. Okurla sahte bir sohbet bu.

Düzeltme: cevabı cümle olarak yazın: "Satışlar iki katına çıktı." Soru, cevabı gerçekten açık kalıyorsa durabilir.

Lint: `staged_runup` ilk satırı puanlar. İkinci ve üçüncü satırdaki "mu/mi" ile kurulan biçim lintte yok; okuyarak bulun.

### 6. Ders veren hatırlatmalar

Önce:
```
Unutmayın: Müşteri her zaman önceliğinizdir.
Şunu asla unutmayın, başarı tesadüf değildir.
Bir düşünün: Son ne zaman müşterinizi dinlediniz?
```

Okura yukarıdan konuşur ve ardından çoğu zaman bir klişe gelir.

Düzeltme: dersi silin, kendi gördüğünüzü anlatın: "Geçen ay 20 müşteriyle görüştük; 14'ü aynı raporu istedi."

Lint: `staged_runup` (puan).

### 7. Etkileşim dilenen kapanışlar

Önce:
```
Siz ne düşünüyorsunuz? Yorumlarda buluşalım! 👇
Katılıyor musunuz?
Beğenmeyi ve kaydetmeyi unutmayın!
Sizce?
Ne dersiniz?
```

LinkedIn'de erişim getirmiyor (van der Blom raporu), okur da kalıbı tanıyor.

Düzeltme: asıl söylediğinizle bitirin. Soru soracaksanız yalnızca bu paylaşıma ait, cevabını gerçekten merak ettiğiniz bir soru sorun: "WhatsApp'tan destek veren ekipler, talepteki artışı nasıl karşıladınız?"

Lint: `engagement_bait` (engelleyen) ve `soft_closer` (puan), son paragrafta. Son satırdaki kapanış lintte yok.

### 8. Şişirilmiş sözcükler

Önce:
```
eşsiz, benzersiz, muhteşem, vazgeçilmez, çığır açan, devrim niteliğinde,
kilit rol oynuyor, büyük önem taşıyor, hayati önem, dönüştürücü,
yolculuk, sinerji, inanılmaz, harika bir deneyim, fark yaratın, değer katın
```

Hiçbir şey göstermeden okura ne hissedeceğini söyleyen sözcükler. Bir tanesi sorun değil; üç tanesi bir arada metni yapay gösterir. "Yolculuk" bir seyahat markasında gerçek anlamıyla kullanılıyorsa tabii ki kalır.

Düzeltme: sözcüğün sakladığı somut ayrıntıyı yazın. Deneyimi övmek yerine deneyimde ne olduğunu söyleyin: "Siparişiniz iki saatte kapınızda."

Lint: `ai_vocabulary` (puan).

### 9. Kurumsal duyuru kalıpları

Önce:
```
Sizlerle paylaşmaktan mutluluk duyuyoruz!
Gururla duyuruyoruz: yeni özelliğimiz yayında!
Heyecanla beklenen an geldi! 🎉
```

Haberden önce duygu geliyor. Her duyuru böyle başladığı için sizinkini anlatmıyor. "Sizlerle" gibi çift çoğul da mesafeli ve resmî duruyor.

Düzeltme: haberi ilk cümleye koyun: "Bordro verilerinizi artık tek tıkla muhasebe programınıza aktarabilirsiniz."

Lint: yargı işi.

### 10. Gereksiz özne ve çeviri cümle yapısı

Önce:
```
Bir kurucu olarak şunu söyleyebilirim ki ben bu dersi zor yoldan öğrendim.
Bu, ekiplerin daha verimli çalışabilmesi anlamına geliyor.
Müşteri deneyiminin iyileştirilmesine yönelik çalışmalarımız sonucunda...
```

Türkçe özneyi fiilden anlar; her cümleye "ben", "biz" ya da "siz" koymak çeviri izi bırakır. "Bir kurucu olarak" İngilizce bir girişin çevirisi; "Bu, ... anlamına geliyor" da öyle. Uzun isim tamlamaları ("iyileştirilmesine yönelik çalışmalarımız") okuru yorar ve kimin ne yaptığını gizler.

Düzeltme: özneyi düşürün, fiille anlatın. "Bu dersi zor yoldan öğrendim." "Ekipler aynı işi yarım günde bitiriyor." "Müşteri deneyimini iyileştirmek için destek saatlerini uzattık."

Lint: yargı işi.

### 11. "Sen" ile "siz" karışması

Önce:
```
Markanızı büyütmek ister misin? Hemen deneyin, farkı gör!
```

Aynı metinde iki hitap, metnin farklı şablonlardan birleştirildiğini ele verir.

Düzeltme: birini seçin ve sonuna kadar koruyun. Markanın kendi geçmiş paylaşımları hangisini kullanıyorsa o. Bir fikir vermek için: LinkedIn'de kişisel paylaşımlar okura çoğunlukla "siz" der ya da hiç hitap etmez; Instagram'da genç bir marka "sen" diyorsa her yerde "sen" der.

Lint: yargı işi.

### 12. Noktalama ve biçim

- Uzun çizgi (İngilizcedeki em dash) gündelik Türkçede neredeyse hiç kullanılmaz; romanda konuşma çizgisi olarak görürüz. Cümle arasında görünce okur yapay zekâyı düşünür. Nokta, virgül, iki nokta ya da parantez kullanın. Lint: `dash_connector`.
- Ünlem yağmuru: her paragrafın ünlemle bitmesi bağırmak gibi okunur. Gerçekten sevinilecek bir haber varsa bir ünlem yeter.
- Paylaşımın içinde başlık gereksiz; her kelimesi büyük harfle başlayan başlık ise üstüne bir de makale havası verir. Lint: `title_case_heading`.
- Emoji madde işaretleri ve markdown kalın yazı: LinkedIn yıldızları olduğu gibi gösterir. Lint: `emoji_bullets`, `markdown_markup`.
- Etiket duvarı: Türkçe LinkedIn'de paylaşımın sonuna eklenen beş altı genel etiket. Van der Blom raporuna göre etiketsiz paylaşımlar %5 ile %10 arası daha iyi gidiyor. Yazarın kendi paylaşımlarında etiket yoksa hiç koymayın.
- Üç nokta (...) Türkçe gündelik yazıda bir insan alışkanlığı; tek başına yapay zekâ işareti sayılmaz. Yazarın örneklerinde varsa kalsın.
- Özel adlara gelen ekleri kesmeyle ayırın: LinkedIn'de, Ayşe'nin, İstanbul'da. Bu bir yapay zekâ işareti değil, yazım kuralı; yine de düzeltin.

## Doğal Türkçe LinkedIn yazısı nasıl duyulur

İyi bir Türkçe LinkedIn paylaşımı, işini bilen birinin bir meslektaşına anlattığı gibi okunur.

- Olay görülen geçmiş zamanla anlatılır: "Eylülde ücretsiz planı kaldırdık."
- Özne çoğu cümlede düşer; fiil kimin yaptığını zaten söyler.
- Rakamlar ve isimler vardır. "Ciddi bir artış" yerine "%30".
- Paragraflar kısadır ama her cümle ayrı satırda durmaz.
- Startup dünyasının İngilizce terimleri (churn, MRR, demo, onboarding) yazar kullanıyorsa kalır; zorla Türkçeleştirmeyin. Kullanmıyorsa Türkçesini yazın.
- "Bence", "açık konuşmak gerekirse" gibi küçük işaretler yazarın kendi sesiyse kalır; yazarın örneklerinde yoksa eklemeyin.
- Kapanış ders vermez. Somut bir gözlemle ya da cevabını gerçekten merak ettiğiniz bir soruyla biter.

## Önce ve sonra

### Kişisel paylaşım

Bir kurucunun kendi profilinden. Bilgiler: destek kanalı e-postadan WhatsApp'a taşındı; ilk yanıt süresi 9 saatten 40 dakikaya indi; gelen talep sayısı %30 arttı; ekibe ikinci bir destek arkadaşı katıldı.

Önce:
```
Müşteri deneyimi, günümüzün dijital dünyasında büyük önem taşımaktadır. 🚀

Biz de bu doğrultuda önemli bir adım attık ve destek kanalımızı e-postadan WhatsApp'a taşıdık.

Sonuç mu? İlk yanıt süremiz 9 saatten 40 dakikaya düştü! 🎉

Bu sadece bir kanal değişikliği değil, aynı zamanda müşterilerimize verdiğimiz değerin bir göstergesidir.

Elbette her şey kolay olmadı. Talep sayısı %30 arttı ve ekibimize ikinci bir destek arkadaşı katıldı.

Unutmayın: Müşteri her zaman önceliğinizdir.

Siz ne düşünüyorsunuz? Yorumlarda buluşalım! 👇

#müşterideneyimi #girişimcilik #whatsapp #startup
```

Sonra:
```
Müşteri desteğimizi e-postadan WhatsApp'a taşıdık. İlk yanıt süremiz 9 saatten 40 dakikaya indi.

Kolay olmadı: gelen talep sayısı %30 arttı ve ekibe ikinci bir destek arkadaşı katıldı.

WhatsApp'tan destek veren ekipler, talepteki artışı nasıl karşıladınız?
```

Değişenler: haber ilk cümlede. Resmî ekler, çeviri karşıtlık, ders veren hatırlatma, etkileşim kapanışı, emojiler ve etiketler gitti. Dört bilginin dördü de yerinde, yeni bilgi eklenmedi.

### Şirket sayfası paylaşımı

Bir İK yazılımının LinkedIn sayfasından. Bilgiler: bordro verileri artık tek tıkla muhasebe programına aktarılıyor; beta sürümünü 120 şirket üç ay kullandı; ay sonu bordro hazırlığı ortalama 2 günden yarım güne indi; özellik tüm paketlerde ek ücretsiz.

Önce:
```
🎉 Heyecanla beklenen an geldi! 🎉

Sizlerle paylaşmaktan büyük mutluluk duyuyoruz: Bordro aktarım özelliğimiz yayında! 🚀

İK süreçlerinizi bir üst seviyeye taşıyacak bu çığır açan özellik ile bordro verilerinizi tek tıkla muhasebe programınıza aktarabilirsiniz.

Beta sürecinde 120 şirket tarafından 3 ay boyunca kullanılan özelliğimiz, ay sonu bordro hazırlık süresini ortalama 2 günden yarım güne indirmiştir.

Üstelik tüm paketlerde ek ücret olmadan! 💯

Siz de hemen deneyin, farkı görün! 👉

#İK #bordro #dijitaldönüşüm #insankaynakları
```

Sonra:
```
Bordro verilerinizi artık tek tıkla muhasebe programınıza aktarabilirsiniz.

Beta sürümünü 120 şirket üç ay boyunca kullandı. Ay sonu bordro hazırlığı ortalama 2 günden yarım güne indi.

Özellik bugünden itibaren tüm paketlerde, ek ücret olmadan açık.
```

Değişenler: duyuru kalıbı yerine haberin kendisi. Edilgen ve resmî cümleler etken ve kısa. Sayfanın sesi "biz" olarak kalabilir; burada okura "siz" diye seslenmek yetti.

Daha uzun bir Türkçe LinkedIn örneği için `examples.md` dosyasına bakın.

## Lint notları

- Türkçe metinde her zaman `--lang tr` verin. Türkçede büyük I'nın küçüğü ı, büyük İ'nin küçüğü i'dir. Lint, `--lang tr` verildiğinde metni bu kurala göre küçültür; verilmezse büyük harfle yazılmış "IŞIK" sözcüğü "işik" olur ve "ışık" içeren bir kalıpla eşleşmez. Türkçe kurallar zaten yalnızca `--lang tr` ile çalışır.
- Türkçe paylaşımda İngilizce kalıplar da varsa lint'i iki kez çalıştırın: bir kez `--lang tr`, bir kez `--lang en`.
- Türkçe kalıplar ek almış hâlleriyle de eşleşir: kalıbın kökü yeterli, fiilin hangi kipte ya da kişide çekildiği fark etmez.
- Engelleyen Türkçe kurallar: `stock_phrase`, `not_x_but_y`, `dramatic_period`, `engagement_bait`, `chatbot_residue`. Puan kuralları: `ai_vocabulary`, `staged_runup`, `formal_suffix`, `soft_closer`, `triads`. Uzun çizgi, markdown ya da her cümlenin ayrı satırda durması gibi biçim kuralları her dilde çalışır.
