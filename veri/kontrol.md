# Örnek veri kontrolü

`kontrol.py` üretir; veri değişince yeniden çalıştırılır. Bütçe % = harcama toplamı / toplam bütçe; iş % = tamamlanan / (toplam − iptal); iki hafta önce = son iki haftanın harcaması ve tamamlanan işleri hariç.

| Proje | Takvim kayması (gün) | Bütçe % | İş % | Fark | 2 hafta önce bütçe / iş / fark | Fark değişimi | İptaller sayılırsa iş % | Açık kritik hata | UAT'deki sürüm |
|---|---|---|---|---|---|---|---|---|---|
| Liman | 0 | 70.0 | 40.0 | **30.0** | 60.0 / 39.0 / 21.0 | +9.0 | 35.6 | 2 | 1 |
| Pusula | 0 | 78.0 | 75.0 | **3.0** | 73.0 / 71.2 / 1.8 | +1.2 | 71.4 | 1 | 1 |
| Atlas | 0 | 38.0 | 40.7 | **-2.7** | 34.0 / 37.1 / -3.1 | +0.4 | 39.0 | 0 | 0 |
| Kervan | 0 | 64.0 | 52.2 | **11.8** | 60.0 / 50.0 / 10.0 | +1.8 | 49.5 | 1 | 0 |
| Çınar | 0 | 82.0 | 80.0 | **2.0** | 78.0 / 75.9 / 2.1 | -0.1 | 75.9 | 4 | 2 |
| Ayna | 0 | 45.0 | 46.7 | **-1.7** | 41.0 / 43.3 / -2.3 | +0.7 | 44.8 | 0 | 0 |
| Köprü | 0 | 88.0 | 84.6 | **3.4** | 84.0 / 80.8 / 3.2 | +0.2 | 80.3 | 1 | 1 |
| Fener | 0 | 28.0 | 24.7 | **3.3** | 24.0 / 21.8 / 2.2 | +1.1 | 24.1 | 0 | 0 |

Beklenen: Liman'da takvim kayması 0, bütçe 70, iş 40, fark 30, iki hafta önce fark 21 (+9); iptaller sayılırsa Liman'ın işi ~35,6'ya düşer. Açık kritik hatada öne çıkan proje Çınar (4): ilk listedeki rakam başka projeyi gösterir, Liman'ı ancak bütçe–iş farkı yakalar. Ekip doluluğu verisi yok.
