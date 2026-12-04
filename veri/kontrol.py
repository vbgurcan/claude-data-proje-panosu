"""Örnek verinin hikâyeyi taşıdığını ölçer; sonucu kontrol.md'ye yazar.
Ölçüler Claude'un SQL'le bulacağı rakamlardır: bütçe %, iş %, fark (şimdi ve iki hafta önce),
iptaller sayılırsa iş %, açık kritik hata, UAT'deki sürüm, takvim kayması."""
import csv
import sys
from datetime import date, timedelta
from pathlib import Path

BURA = Path(__file__).parent
harcama_haftalari = sorted({r["hafta_baslangic"] for r in csv.DictReader(open(BURA / "finans__harcamalar.csv", encoding="utf-8"))})
ESIK_HARCAMA = harcama_haftalari[-3]   # son iki hafta hariç = iki hafta önce
ESIK_IS = str(date.fromisoformat(harcama_haftalari[-1]) - timedelta(days=8))


def oku(ad):
    with open(BURA / ad, encoding="utf-8") as f:
        return list(csv.DictReader(f))


projeler = oku("is_takip__projeler.csv")
butce = {r["proje_id"]: int(r["toplam_butce_tl"]) for r in oku("finans__butceler.csv")}
harc = oku("finans__harcamalar.csv")
kal = oku("is_takip__is_kalemleri.csv")
hata = oku("is_takip__hatalar.csv")
sur = oku("is_takip__surumler.csv")

satirlar = ["| Proje | Takvim kayması (gün) | Bütçe % | İş % | Fark | 2 hafta önce bütçe / iş / fark | Fark değişimi | İptaller sayılırsa iş % | Açık kritik hata | UAT'deki sürüm |",
            "|---|---|---|---|---|---|---|---|---|---|"]
for p in projeler:
    pid = p["proje_id"]
    kayma = (date.fromisoformat(p["tahmini_bitis"]) - date.fromisoformat(p["planlanan_bitis"])).days
    h_simdi = sum(int(r["tutar_tl"]) for r in harc if r["proje_id"] == pid)
    h_once = sum(int(r["tutar_tl"]) for r in harc if r["proje_id"] == pid and r["hafta_baslangic"] <= ESIK_HARCAMA)
    k = [r for r in kal if r["proje_id"] == pid]
    gecerli = [r for r in k if r["durum"] != "İptal"]
    tam = sum(r["durum"] == "Tamamlandı" for r in gecerli)
    tam_once = sum(r["durum"] == "Tamamlandı" and r["tamamlanma_tarihi"] <= ESIK_IS for r in gecerli)
    b, b0 = 100 * h_simdi / butce[pid], 100 * h_once / butce[pid]
    i, i0 = 100 * tam / len(gecerli), 100 * tam_once / len(gecerli)
    i_iptalli = 100 * tam / len(k)
    kritik = sum(r["proje_id"] == pid and r["oncelik"] == "Kritik" and r["durum"] == "Açık" for r in hata)
    uat = sum(r["proje_id"] == pid and r["durum"] == "Kullanıcı kabul testinde" for r in sur)
    satirlar.append(f"| {p['proje_adi']} | {kayma} | {b:.1f} | {i:.1f} | **{b - i:.1f}** | {b0:.1f} / {i0:.1f} / {b0 - i0:.1f} | "
                    f"{(b - i) - (b0 - i0):+.1f} | {i_iptalli:.1f} | {kritik} | {uat} |")

metin = "\n".join([
    "# Örnek veri kontrolü",
    "",
    "`kontrol.py` üretir; veri değişince yeniden çalıştırılır. Bütçe % = harcama toplamı / toplam bütçe; "
    "iş % = tamamlanan / (toplam − iptal); iki hafta önce = son iki haftanın harcaması ve tamamlanan işleri hariç.",
    "",
    *satirlar,
    "",
    "Beklenen: Liman'da takvim kayması 0, bütçe 70, iş 40, fark 30, iki hafta önce fark 21 (+9); "
    "iptaller sayılırsa Liman'ın işi ~35,6'ya düşer. Açık kritik hatada öne çıkan proje Çınar (4): "
    "ilk listedeki rakam başka projeyi gösterir, Liman'ı ancak bütçe–iş farkı yakalar. Ekip doluluğu verisi yok.",
])
(BURA / "kontrol.md").write_text(metin + "\n", encoding="utf-8")
sys.stdout.reconfigure(encoding="utf-8")
print(metin)
