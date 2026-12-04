"""Claude Data videosunun örnek verisi: 8 uydurma yazılım projesi (gerçek şirket, kişi ya da müşteri yok).

Liman projesinin hikâyesi veriye gömülü: bütçenin %70'i harcanmış, işin %40'ı bitmiş; bütçe–ilerleme farkı son
iki haftada 21'den 30 puana açılmış. İlerleme = tamamlanan iş kalemi / (toplam − iptal).
Ekip doluluğu verisi bilerek yok; tahmini bitiş tarihleri bilerek hiç güncellenmemiş (videodaki 3. adım).

İki "sistem" = BigQuery'de iki veri seti:
  finans    → butceler, harcamalar
  is_takip  → projeler, is_kalemleri, hatalar, surumler
Dosya adı veri_seti__tablo.csv biçimindedir (finans__butceler.csv → finans veri seti, butceler tablosu).

Kullanım: python uret.py [YYYY-AA-GG]
  Veri tarihi bir pazartesi olmalı; varsayılan 2026-11-30 (videodaki dosyalar). Panoyu kendi gününüzde güncel
  görmek için en yakın pazartesiyle yeniden üretin; aynı tohumla aynı hikâye çıkar. CSV'ler bu klasöre yazılır.
Kontrol: python kontrol.py  (beklenen rakamları kontrol.md'ye yazar)
"""
import csv
import random
import sys
from datetime import date, timedelta
from pathlib import Path

BURA = Path(__file__).parent
R = random.Random(20261109)
BUGUN = date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else date(2026, 11, 30)   # veri tarihi, pazartesi
assert BUGUN.weekday() == 0, "veri tarihi pazartesi olmalı"
ESIK = BUGUN - timedelta(days=15)      # "iki hafta önce": iki hafta önceki pazar akşamı
SON_HAFTA = BUGUN - timedelta(days=7)  # son tam haftanın pazartesi
ESIK_HAFTA = BUGUN - timedelta(days=21)  # iki hafta öncesine kadar sayılan son hafta

# id, ad, açıklama, müşteri, yönetici, başlangıç, planlanan bitiş, bütçe TL, kalem sayısı (iptal hariç), iptal,
# bütçe % (şimdi, iki hafta önce), iş % (şimdi, iki hafta önce), açık kritik hata, UAT'deki sürüm
PROJELER = [
    ("P01", "Liman", "Marina yönetim yazılımı: tekne bağlama, rezervasyon, faturalama", "Örnek Marina İşletmesi", "Selin A.",
     date(2026, 3, 2), date(2027, 2, 26), 4_800_000, 200, 25, (70, 60), (40, 39), 2, 1),
    ("P02", "Pusula", "Belediye e-başvuru portalı", "Örnek Belediye", "Murat T.",
     date(2026, 1, 12), date(2026, 12, 18), 3_200_000, 160, 8, (78, 73), (75, 71), 1, 1),
    ("P03", "Atlas", "Kurumsal insan kaynakları portalı", "Örnek Holding", "Deniz Y.",
     date(2026, 5, 4), date(2027, 4, 30), 2_600_000, 140, 6, (38, 34), (41, 37), 0, 0),
    ("P04", "Kervan", "Lojistik sevkiyat takip sistemi", "Örnek Lojistik A.Ş.", "Can B.",
     date(2026, 2, 2), date(2027, 1, 29), 3_900_000, 180, 10, (64, 60), (52, 50), 1, 0),
    ("P05", "Çınar", "Hastane randevu ve kabul sistemi", "Örnek Eğitim ve Araştırma Hastanesi", "Elif K.",
     date(2025, 12, 1), date(2026, 12, 11), 5_400_000, 220, 12, (82, 78), (80, 76), 4, 2),
    ("P06", "Ayna", "Kamu raporlama ve gösterge sistemi", "Örnek Kamu Kurumu", "Burak S.",
     date(2026, 4, 6), date(2027, 3, 26), 2_100_000, 120, 5, (45, 41), (47, 43), 0, 0),
    ("P07", "Köprü", "Kurum içi entegrasyon katmanı (API geçidi)", "Örnek Enerji Şirketi", "Zeynep D.",
     date(2025, 11, 3), date(2026, 12, 4), 2_900_000, 130, 7, (88, 84), (85, 81), 1, 1),
    ("P08", "Fener", "Saha ekipleri mobil uygulaması", "Örnek Altyapı İdaresi", "Okan E.",
     date(2026, 7, 6), date(2027, 6, 25), 3_500_000, 170, 4, (28, 24), (25, 22), 0, 0),
]

KONU = {
    "P01": ["Tekne bağlama planı", "Rezervasyon ekranı", "Faturalama entegrasyonu", "Kıyı tesisi elektrik ve su sayacı", "Mobil giriş",
            "Yat sahibi portalı", "Liman ücret tarifesi", "Bakım iş emri", "Rıhtım doluluk haritası", "Ödeme altyapısı"],
    "P02": ["Başvuru formu", "Belge yükleme", "E-imza entegrasyonu", "Başvuru takip ekranı", "Bildirim servisi", "Yetki yönetimi"],
    "P03": ["İzin talepleri", "Bordro görüntüleme", "Performans değerlendirme", "Organizasyon şeması", "Tek oturum açma"],
    "P04": ["Sevkiyat planlama", "Araç takip haritası", "Teslimat kanıtı", "Rota optimizasyonu", "Müşteri bildirimleri"],
    "P05": ["Randevu takvimi", "Hasta kabul", "Poliklinik ekranı", "SMS hatırlatma", "Hekim çalışma planı", "Raporlama"],
    "P06": ["Gösterge kartları", "Veri aktarımı", "Rapor şablonları", "Yetkilendirme", "Dışa aktarma"],
    "P07": ["API geçidi", "Kimlik doğrulama", "Hız sınırlama", "Kayıt ve izleme", "Servis kataloğu"],
    "P08": ["Saha iş emri", "Çevrimdışı çalışma", "Fotoğraf ekleme", "Konum takibi", "Arıza bildirimi"],
}
TUR = ["Analiz", "Tasarım", "Geliştirme", "Geliştirme", "Geliştirme", "Test"]
EK = ["ekranı", "servisi", "veri modeli", "testleri", "iyileştirmesi", "raporu", "entegrasyonu", "doğrulaması"]


def pazartesi(d):
    return d - timedelta(days=d.weekday())


def gun_arasi(a, b):
    return a + timedelta(days=R.randint(0, max(0, (b - a).days)))


def yaz(ad, satirlar, basliklar):
    with open(BURA / ad, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(basliklar)
        w.writerows(satirlar)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    projeler, butceler, harcamalar, kalemler, hatalar, surumler = [], [], [], [], [], []
    h_no = k_no = b_no = s_no = 1
    for (pid, ad, acik, mus, yon, bas, bit, butce, n, iptal, (b_simdi, b_once), (i_simdi, i_once), kritik, uat) in PROJELER:
        projeler.append([pid, ad, acik, mus, yon, bas, bit, bit, "Devam ediyor"])
        butceler.append([pid, ad, butce])

        # --- harcamalar: iki hafta öncesine kadar b_once, son iki haftada b_simdi'ye ---
        haftalar = []
        h = pazartesi(bas)
        while h <= SON_HAFTA:
            haftalar.append(h)
            h += timedelta(days=7)
        once_h = [x for x in haftalar if x <= ESIK_HAFTA]
        son_h = [x for x in haftalar if x > ESIK_HAFTA]
        hedef_once = round(butce * b_once / 100)
        hedef_son = round(butce * b_simdi / 100) - hedef_once
        agirlik = [R.uniform(0.8, 1.2) for _ in once_h]
        toplam_a = sum(agirlik)
        tutarlar = [round(hedef_once * a / toplam_a / 100) * 100 for a in agirlik]
        tutarlar[-1] += hedef_once - sum(tutarlar)
        for hf, t in zip(once_h, tutarlar):
            if t > 40_000 and R.random() < 0.15:
                lis = round(t * R.uniform(0.15, 0.3) / 100) * 100
                harcamalar.append([f"H{h_no:05d}", pid, hf, "Lisans ve altyapı", lis]); h_no += 1
                t -= lis
            harcamalar.append([f"H{h_no:05d}", pid, hf, "Personel", t]); h_no += 1
        if pid == "P01":   # Liman: son iki haftada dış hizmet faturası
            personel = round(butce * 0.012 / 100) * 100
            dis = hedef_son - 2 * personel
            for hf in son_h:
                harcamalar.append([f"H{h_no:05d}", pid, hf, "Personel", personel]); h_no += 1
            harcamalar.append([f"H{h_no:05d}", pid, son_h[0], "Dış hizmet", dis]); h_no += 1
        else:
            yarim = round(hedef_son / 2 / 100) * 100
            for hf, t in zip(son_h, [yarim, hedef_son - yarim]):
                harcamalar.append([f"H{h_no:05d}", pid, hf, "Personel", t]); h_no += 1

        # --- iş kalemleri ---
        tam_once = round(n * i_once / 100)
        tam_simdi = round(n * i_simdi / 100)
        if pid == "P01":
            tam_once, tam_simdi = 78, 80          # 39 % → 40 %
        devam = min(n - tam_simdi, R.randint(8, 16))
        durumlar = ["Tamamlandı"] * tam_simdi + ["Devam ediyor"] * devam + ["Yapılacak"] * (n - tam_simdi - devam) + ["İptal"] * iptal
        tamam_sira = 0
        for d in durumlar:
            konu = R.choice(KONU[pid])
            olus = gun_arasi(bas, min(bas + timedelta(days=60), BUGUN))
            tamam = iptal_t = ""
            if d == "Tamamlandı":
                if tamam_sira < tam_once:
                    tamam = gun_arasi(max(olus, bas + timedelta(days=14)), ESIK)
                else:
                    tamam = gun_arasi(ESIK + timedelta(days=1), BUGUN - timedelta(days=1))
                tamam_sira += 1
            elif d == "İptal":
                iptal_t = gun_arasi(olus, BUGUN - timedelta(days=3))
            kalemler.append([f"K{k_no:05d}", pid, f"{konu} {R.choice(EK)}", R.choice(TUR), d, olus, tamam, iptal_t, R.choice([1, 2, 3, 3, 5, 8])])
            k_no += 1

        # --- hatalar ---
        for i in range(R.randint(18, 45) + kritik):
            acilis = gun_arasi(bas + timedelta(days=30), BUGUN - timedelta(days=1))
            if i < kritik:
                onc, dur = "Kritik", "Açık"
            else:
                onc = R.choices(["Kritik", "Yüksek", "Orta", "Düşük"], [1, 4, 8, 6])[0]
                dur = "Çözüldü" if (onc == "Kritik" or R.random() < 0.8) else "Açık"
            coz = gun_arasi(acilis, BUGUN - timedelta(days=1)) if dur == "Çözüldü" else ""
            hatalar.append([f"B{b_no:05d}", pid, f"{R.choice(KONU[pid])} hatası", onc, dur, acilis, coz])
            b_no += 1

        # --- sürümler ---
        kac = max(2, (BUGUN - bas).days // 60)
        for s in range(1, kac + 1):
            if s > kac - uat:
                dur, uat_b, yay = "Kullanıcı kabul testinde", BUGUN - timedelta(days=R.randint(3, 15)), ""
            elif s == kac and uat == 0:
                dur, uat_b, yay = "Geliştirmede", "", ""
            else:
                uat_b = bas + timedelta(days=60 * s - 14)
                dur, yay = "Yayında", uat_b + timedelta(days=R.randint(7, 14))
            surumler.append([f"S{s_no:04d}", pid, f"{s // 3 + 1}.{s % 3}", dur, uat_b, yay])
            s_no += 1

    yaz("is_takip__projeler.csv", projeler,
        ["proje_id", "proje_adi", "aciklama", "musteri", "proje_yoneticisi", "baslangic_tarihi", "planlanan_bitis", "tahmini_bitis", "durum"])
    yaz("is_takip__is_kalemleri.csv", kalemler,
        ["kalem_id", "proje_id", "baslik", "tur", "durum", "olusturma_tarihi", "tamamlanma_tarihi", "iptal_tarihi", "efor_puani"])
    yaz("is_takip__hatalar.csv", hatalar,
        ["hata_id", "proje_id", "baslik", "oncelik", "durum", "acilis_tarihi", "cozulme_tarihi"])
    yaz("is_takip__surumler.csv", surumler,
        ["surum_id", "proje_id", "surum_no", "durum", "uat_baslangic", "yayin_tarihi"])
    yaz("finans__butceler.csv", butceler, ["proje_id", "proje_adi", "toplam_butce_tl"])
    yaz("finans__harcamalar.csv", harcamalar, ["harcama_id", "proje_id", "hafta_baslangic", "kalem", "tutar_tl"])
    for ad, s in [("projeler", projeler), ("is_kalemleri", kalemler), ("hatalar", hatalar), ("surumler", surumler),
                  ("butceler", butceler), ("harcamalar", harcamalar)]:
        print(f"{ad}: {len(s)} satır")


if __name__ == "__main__":
    main()
