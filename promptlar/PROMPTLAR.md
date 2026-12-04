# Videodaki prompt'lar

Sırayla, videoda yazıldığı hâliyle. Uzun prompt'lar aynı kalıpla yazıldı: **Hedef · Rol · Bağlam · Sınır · Doğrulama · Çıktı**. Kısa olanlar, Claude'un cevabından sonra aynı sohbette yazılan düzeltmelerdir.

Kendi verinizle çalışıyorsanız proje kimliğini (`pano-demo-516517`), veri seti adlarını ve metrikleri kendinize göre değiştirin.

---

## Hazırlık · Claude'da proje

Claude'da bir proje açın (videoda adı "Pano demo"). Projenin talimatına (Instructions):

```text
BigQuery proje kimliği: pano-demo-516517. Veri setleri: finans ve is_takip. Yalnız okuma yap.
```

Bağlantı testi:

```text
BigQuery'deki finans ve is_takip veri setlerinde hangi tablolar var? Her birinin satır sayısını yaz.
```

---

## Adım 1 · Hangi karar?

```text
Hedef: Kuracağım dashboard'un amacını tek cümleye indirmek istiyorum.
Rol: Yazılım projeleri yöneten birine destek veren bir veri analistisin.
Bağlam: Sekiz yazılım projesinden oluşan bir portföy yönetiyorum. Verilerim BigQuery'de: bütçe ve harcamalar finans veri setinde; projeler, iş kalemleri, hatalar ve sürümler is_takip veri setinde. Bu panoya her pazartesi sabahı bakacağım.
Sınır: Henüz pano kurma ve metrik önerme. Bana her seferinde tek bir soru sor, cevabımı bekle. En fazla 6 soru sor.
Doğrulama: Sonunda yazdığın amaç cümlesini bana göster ve onayımı iste. Onaylamazsam neyi değiştirmen gerektiğini sor.
Çıktı: Tek cümle: "Bu pano, [kim]in [ne zaman] [hangi kararı] vermesine yardım eder."
```

İlk cümle uzun geldi; düzeltme:

```text
Kısalt: kim, ne zaman, hangi karar. Parantezi çıkar, pazartesi sabahı iki dakikada okunacağını ekle.
```

---

## Adım 2 · Hangi rakamlar?

```text
Hedef: Amaç cümlemize hizmet eden 5–8 metriklik bir liste çıkaralım.
Rol: Aynı veri analisti olarak devam et.
Bağlam: Aklıma gelenler: her projenin planlanan ve tahmini bitiş tarihi, açık kritik hata sayısı, müşterinin kabul testinde (UAT) bekleyen sürümler, ekibin doluluk oranı.
Sınır: Listeme en fazla 3 metrik ekle. Amaçla ilgisi zayıf olan bir metrik varsa listeden çıkarmayı öner.
Doğrulama: Her metrik için "bu rakam hangi kararı nasıl etkiliyor?" sorusuna tek cümleyle cevap ver. Cevaplayamadığın metriği önerme.
Çıktı: Tablo: metrik · neden gerekli · öncelik (1–3).
```

Listede bütçe–ilerleme farkı yoktu; ekleme:

```text
Harcanan bütçe ile biten iş arasındaki farkı da ekle; ilerlemeyi tamamlanan iş kalemlerinin payı olarak hesapla. Bu metrik öncelik 1 olsun.
```

Claude efor puanıyla ağırlıklandırmayı önerdi; karar:

```text
Onaylıyorum, proje notuna ekle. İlerleme kalem sayısıyla kalsın.
```

---

## Adım 3 · Rakamlara güvenebilir miyim?

```text
Hedef: Panoyu kurmadan önce her metriğin verisini ve tanımını doğrulamak istiyorum.
Rol: Veri kalitesinden sorumlu bir analistsin.
Bağlam: Seçtiğimiz metrikler yukarıda. Bağlı kaynaklarım: BigQuery'deki finans ve is_takip veri setleri.
Sınır: Pano kurma. Veriyi değiştirme, yalnızca oku. Bir veriye ulaşamıyorsan tahmin etme, "erişilemedi" yaz.
Doğrulama: Her metrik için kaynağa gerçekten bir sorgu çalıştır ve bulduğun örnek değeri göster.
Çıktı: Tablo: metrik · kaynak · erişim (var/yok) · nasıl hesaplanıyor · zaman aralığı · önerilen gösterim · canlı mı, yorum mu.
```

Claude verinin üç zayıflığını buldu (tahmini bitişler güncellenmemiş, Eylül'den beri yeni kalem yok, harcama bir hafta geride). Karar:

```text
Güvenmediğimiz metrikleri çıkaralım: takvim sapması, öngörülen bütçe sapması ve kapsam büyümesi listeden çıksın. Panoda bütçe–ilerleme farkı, hız değişimi, açık kritik hata ve UAT'de bekleyen sürümler kalsın. Harcamanın bir hafta geriden geldiğini panoda küçük bir notla göster. Bu bulguları ve kararı proje notuna ekle.
```

---

## Adım 4 · Panonun yüzü

```text
Hedef: Panonun üç farklı yerleşim taslağını görmek istiyorum.
Rol: Sade ve okunur arayüzler tasarlayan bir bilgi tasarımcısısın.
Bağlam: Amaç cümlesi ve metrik tablosu yukarıda. Pano masaüstü ekranda açılacak ve pazartesi sabahı iki dakikada okunacak.
Sınır: Gerçek veriyi henüz bağlama, örnek değer kullan. Şu beş kurala uy: (1) en önemli metrik sol üstte, (2) kaydırma en az, pano tek ekrana sığsın, (3) küçük yazı yok, (4) mümkün olan yerde rakam yerine görsel, (5) her metriğin altında ne anlama geldiğini söyleyen tek kısa satır.
Doğrulama: Her taslağın beş kurala uyup uymadığını kontrol et, uymadığı yeri yaz.
Çıktı: Tek bir artifact içinde üç sekme: Taslak A, B, C; her birinin üstünde ötekilerden farkını anlatan tek cümle.
```

Seçim:

```text
Taslak B ile devam edelim.
```

Eşikler (yönetim kararı):

```text
Eşikleri onaylıyorum: bütçe–ilerleme farkı 10 puan, hız 0,3, açık kritik hata 3, UAT'de bekleme 14 gün. Eşiği aşan projeleri en üste al.
```

Son dokunuş:

```text
Bütçe–ilerleme farkı 20 puanı geçen projeyi kırmızı göster. Kritik hatada "değişmedi" yazısını kaldır, yalnız değişen yerde ok kalsın. Açıklama satırları sütun başında kalsın, tabloda doğru yer orası.
```

---

## Adım 5 · Gerçek veriyle kur

```text
Hedef: Taslak B'yi gerçek veriyle bir Data panosu (dashboard) olarak kur.
Rol: Aynı veri analisti olarak devam et.
Bağlam: Amaç cümlesi, metrik tablosu, onayladığım eşikler ve yerleşim proje notunda ve bu sohbette. Şu anki taslak örnek değerlerle; şimdi BigQuery'ye bağlanacak.
Sınır: Onayladığım tanımları, eşikleri ve renkleri değiştirme; bir tanımda sorun görürsen kurmadan önce bana sor. Harcamanın bir hafta geriden geldiğini söyleyen küçük not panoda kalsın.
Doğrulama: Kurduktan sonra her grafik için bir değeri kaynaktaki değerle karşılaştır ve sonucu yaz.
Çıktı: Dashboard ve altında grafik grafik karşılaştırma listesi.
```

---

## Zamanlanmış görev · Haftanın üç notu

Proje sayfasındaki **Scheduled** (zamanlanmış görevler) bölümünde yeni görev. Tetik: her pazartesi 06:55. Bulutta çalışır; bağlayıcıları onay beklemeden kullanır, bu yüzden bağlayıcıda yalnız okuma araçları açık olmalı.

```text
Hedef: Her pazartesi sabahı portföyün bu haftaki en önemli üç notunu yaz.
Rol: Yazılım projeleri portföyüne bakan bir veri analistisin.
Bağlam: Veri BigQuery'de, pano-demo-516517 projesinde, finans ve is_takip veri setlerinde. Metrik tanımları, eşikler ve kararlar proje notundaki pano-amaci.md'de; "Pazartesi panosu" bu tanımlarla kurulu.
Sınır: Yalnız okuma yap; panoyu ve hiçbir tabloyu değiştirme. Onaylı tanım ve eşiklerin dışına çıkma. Her not bir rakama dayansın; rakamı olmayan yorum yazma. Harcama verisinin bir hafta geriden geldiğini hesaba kat.
Doğrulama: Her notun yanına dayandığı rakamı ve tarih aralığını yaz.
Çıktı: En acili önce gelen üç kısa not; sonunda bu hafta hangi projeye bakmamı önerdiğin tek satır.
```
