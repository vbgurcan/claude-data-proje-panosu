# Claude Data ile Proje Panosu: Google BigQuery'den 5 Adımda

Her pazartesi gerçekten açılan bir proje portföyü panosu. Veri Google BigQuery'de, panoyu Claude Data (eski adıyla Claude Dashboards) kuruyor. Bu depoda videodaki **bütün prompt'lar** ve **örnek veri** var: videoyu izlerken birlikte kurabilirsiniz.

▶️ **Video:** [Claude Data: Projelerinizi İzleyin, İşinizi Takip Edin (Google BigQuery ile)](https://www.youtube.com/@volkan-barbaros-gurcan) · YouTube, Türkçe, 16 dk

> Videoda prompt'lar YouTube açıklamasına sığmadı (5.000 karakter sınırı); hepsi burada, kopyalanabilir hâlde.

## Panonun sorusu

> **Bu hafta hangi projeye müdahale etmeliyim?**

Pano güzel görünsün diye değil, pazartesi sabahı iki dakikada bu soruya cevap versin diye kuruldu. Dört metrik var:

| Metrik | Ne ölçer | Eşik |
|---|---|---|
| **Bütçe–ilerleme farkı** | Harcanan bütçe % − biten iş % | 10 puan turuncu · 20 puan kırmızı |
| **Hız değişimi** | Son iki haftada biten iş ÷ önceki dört haftanın iki haftalık ortalaması | 0,3 altı turuncu |
| **Açık kritik hata** | Projedeki açık kritik hata sayısı | 3 ve üstü turuncu |
| **UAT'de bekleyen sürüm** | Müşteri kabul testinde bekleme süresi | 14 gün üstü turuncu |

Eşiği aşan projeler panonun en üstünde durur. Eşikler aracın varsayımı değil, yönetim kararıdır: kendi işinize göre değiştirin.

## Beş adım

1. **Hangi karar?** Amaç cümlesi. Claude tek tek soru sorar, siz onaylarsınız; cümle proje notuna kaydedilir.
2. **Hangi rakamlar?** Her metrik için: bu rakam hangi kararı değiştiriyor? Cevabı olmayan metrik panoya girmez.
3. **Rakamlara güvenebilir miyim?** Her metriğin değeri kaynağında sorgulanır. Kural: *"Tahmin etme, erişilemedi yaz."*
4. **Panonun yüzü.** Üç yerleşim taslağı, beş tasarım kuralı, eşik onayı.
5. **Gerçek veriyle kur.** Her grafik kaynaktaki değerle karşılaştırılır.

Sonra: değerin arkasındaki SQL, ekiple paylaşım (herkes kendi BigQuery erişimiyle görür), Artifacts sayfasından açıp ↻ ile yeniden çekmek ve her pazartesi 06:55'te "Haftanın üç notu"nu yazan zamanlanmış görev.

👉 Prompt'ların tamamı: [`promptlar/PROMPTLAR.md`](promptlar/PROMPTLAR.md)

## Proje yönetimi açısından

- **Bütçe–ilerleme farkı, kazanılmış değer analizinin (earned value) sade hâlidir.** Örnekteki Liman projesinde bütçe 4,8 milyon TL, harcanan (AC) 3,36 milyon TL, biten işin değeri (EV) 1,92 milyon TL. Maliyet performans endeksi CPI = EV / AC = 0,57: harcanan her 1 liraya 57 kuruşluk iş. Bu verimlilik sürerse proje yaklaşık 8,4 milyon TL'de biter (EAC = BAC / CPI); bu tahmin takvime bağlı değildir. Bütçede kalmak için kalan işte CPI 2,0 gerekir (TCPI). Panoda yalnız bütçe–ilerleme farkı durur; bu hesaplar aynı iki sayıdan çıkar.
- **İki sınır.** İlerleme iş kalemi sayısıyla ölçülür, efor ağırlığı yoktur; gerçek projede EV'yi efor puanıyla ya da kilometre taşlarıyla hesaplayın. Güvenilir bir takvim olmadığı için planlanan değer (PV) ve SPI de yoktur.
- **Sıfır, "sorun yok" demek değil.** Örnek veride takvim sapması ve kapsam büyümesi her projede sıfır görünüyor: tahmini bitiş tarihleri hiç güncellenmemiş, Eylül'den beri yeni iş kalemi açılmamış. Tahmini bitiş tarihine dayanan bütçe öngörüsü de panoya girmedi (CPI'ya dayalı EAC takvimden bağımsızdır, yukarıda). Güvenmediğiniz rakamı panoya koymayın.
- **Harcama verisi bir hafta geriden gelir.** Panoda küçük bir notla durur; zamanlanmış görev de bunu hesaba katar.

## Örnek veri

Bir yazılım şirketinin pazartesi portföy toplantısını taklit eden **8 uydurma proje** (Liman, Pusula, Atlas, Kervan, Çınar, Ayna, Köprü, Fener). Şirket, müşteri ve kişi adları gerçek değildir.

| Dosya | BigQuery veri seti · tablo | Satır |
|---|---|---|
| [`veri/finans__butceler.csv`](veri/finans__butceler.csv) | `finans` · `butceler` | 8 |
| [`veri/finans__harcamalar.csv`](veri/finans__harcamalar.csv) | `finans` · `harcamalar` | 349 |
| [`veri/is_takip__projeler.csv`](veri/is_takip__projeler.csv) | `is_takip` · `projeler` | 8 |
| [`veri/is_takip__is_kalemleri.csv`](veri/is_takip__is_kalemleri.csv) | `is_takip` · `is_kalemleri` | 1.397 |
| [`veri/is_takip__hatalar.csv`](veri/is_takip__hatalar.csv) | `is_takip` · `hatalar` | 283 |
| [`veri/is_takip__surumler.csv`](veri/is_takip__surumler.csv) | `is_takip` · `surumler` | 34 |

Hepsini birden indirmek için: **Code → Download ZIP**.

**Veri tarihi 30 Kasım 2026.** Hız ve UAT bekleme süresi tarihe bağlıdır; günler geçtikçe değişir. Panoyu kendi gününüzde videodakine yakın görmek için veriyi en yakın pazartesiyle yeniden üretin (Python 3, ek kütüphane gerekmez):

```bash
cd veri
python uret.py 2026-12-07   # bir pazartesi
python kontrol.py           # beklenen rakamlar → kontrol.md
```

Beklenen (30 Kasım verisiyle): Liman bütçe %70, iş %40, fark 30 puan (iki hafta önce 21); açık kritik hatada en yüksek Çınar (4). Ayrıntı [`veri/kontrol.md`](veri/kontrol.md).

## BigQuery'ye yükleme

1. [BigQuery sandbox](https://docs.cloud.google.com/bigquery/docs/sandbox) ile ücretsiz bir proje açın (kart istemez).
2. İki veri seti oluşturun: `finans` ve `is_takip`.
3. Her CSV için **Create table → Upload**: tablo adı dosya adındaki `__` işaretinden sonraki kısım (`butceler`, `harcamalar` …), şema **Auto detect**, **Header rows to skip: 1**.
4. Claude'da kenar çubuğundaki **Plugins** sayfasından Google'ın resmî BigQuery bağlayıcısını ekleyin; okuma araçlarına izin verin, yazma ve silme araçlarını kapatın.

**Sandbox'ta 60 gün sınırı.** Tablolar 60 gün sonra kendiliğinden silinir; pano o gün boş açılır. Kalıcı yapmak için: projede faturalandırmayı açın (Upgrade), veri setinde **Details › Edit details › Default table expiration** ayarını kapatın ve önceden yüklenen tabloları yeniden yükleyin (eski tablolar 60 günle kalır). Ya da şirketinizin kendi kalıcı veri kaynağını bağlayın.

## Kaynaklar

- Anthropic, Claude Data duyurusu (8 Ekim 2026): https://claude.com/resources/articles/dashboards-and-motion
- Claude Yardım Merkezi, Claude Data: https://support.claude.com/en/articles/17454700
- Claude Yardım Merkezi, connector'lar ve Plugins sayfası: https://support.claude.com/en/articles/17740565
- Claude Yardım Merkezi, Artifacts: https://support.claude.com/en/articles/17153992
- Google Cloud, BigQuery sandbox: https://docs.cloud.google.com/bigquery/docs/sandbox
- Google Cloud, veri seti ayarlarını değiştirmek: https://docs.cloud.google.com/bigquery/docs/updating-datasets

Menü ve plan adları değişebilir; 4 Aralık 2026'daki hâlidir.

## Hata ve öneri

Bir adım çalışmadıysa ya da veriyle ilgili bir hata gördüyseniz [Issues](../../issues) bölümüne yazın. İşinize yaradıysa ⭐ vererek başkalarının da bulmasına yardım edebilirsiniz.

---

**English summary.** Prompts and sample data for a Turkish YouTube tutorial: building a weekly project-portfolio dashboard with Claude Data (formerly Claude Dashboards) on top of Google BigQuery, in five steps (decision → metrics → data validation → layout and thresholds → build with real data), plus sharing, refresh and a scheduled Monday-morning note. Sample data: 8 fictional software projects, six CSV files (`dataset__table.csv`). The budget–progress gap used on the dashboard is a simplified earned-value (CPI) view.

Kanal: [Volkan Barbaros Gürcan · YouTube](https://www.youtube.com/@volkan-barbaros-gurcan)
