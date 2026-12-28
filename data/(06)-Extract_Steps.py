# iPhone Sağlık dışa aktarımından YALNIZCA günlük adım ve yürüme mesafesini alır.
# Google Colab'da çalıştır: dosyayı seçmen istenir, sonunda adimlar.csv iner.
# Nabız, kilo, doğum tarihi gibi diğer kayıtlar çıktıya yazılmaz.
import csv
import sys
import zipfile
from collections import defaultdict
from xml.etree.ElementTree import iterparse

ADIM = "HKQuantityTypeIdentifierStepCount"
MESAFE = "HKQuantityTypeIdentifierDistanceWalkingRunning"
KM = {"km": 1.0, "m": 0.001, "mi": 1.609344}


def gunluk_topla(zip_yolu, ilk_gun="2026-01-01"):
    """Her gün için (adım, km) döndürür. Telefon ve saat aynı yürüyüşü
    iki kez saymasın diye kaynakları toplamaz, günün en yüksek kaynağını alır."""
    toplam = {ADIM: defaultdict(float), MESAFE: defaultdict(float)}
    with zipfile.ZipFile(zip_yolu) as z:
        # Ana dosyanın adı telefonun diline göre değişebilir; en büyük XML odur.
        xmller = [i for i in z.infolist()
                  if i.filename.lower().endswith(".xml") and "cda" not in i.filename.lower()]
        if not xmller:
            raise SystemExit("Zip içinde Sağlık verisi bulunamadı. Doğru dosyayı seçtin mi?")
        with z.open(max(xmller, key=lambda i: i.file_size)) as f:
            olaylar = iterparse(f, events=("start", "end"))
            _, kok = next(olaylar)
            for olay, e in olaylar:
                if olay != "end":
                    continue
                if e.tag == "Record" and e.get("type") in toplam:
                    gun = e.get("startDate", "")[:10]
                    if gun >= ilk_gun:
                        carpan = KM.get(e.get("unit"), 1.0) if e.get("type") == MESAFE else 1.0
                        toplam[e.get("type")][gun, e.get("sourceName")] += float(e.get("value")) * carpan
                if e.tag in ("Record", "Workout", "ActivitySummary", "Correlation"):
                    kok.clear()  # büyük dosyada bellek dolmasın
    sonuc = defaultdict(lambda: [0.0, 0.0])
    for sira, tur in enumerate((ADIM, MESAFE)):
        for (gun, _), deger in toplam[tur].items():
            sonuc[gun][sira] = max(sonuc[gun][sira], deger)
    return dict(sorted(sonuc.items()))


def yaz(gunler, cikti="adimlar.csv"):
    with open(cikti, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["tarih", "adim", "km"])
        for gun, (adim, km) in gunler.items():
            w.writerow([gun, round(adim), round(km, 2)])
    print(f"{len(gunler)} gün yazıldı: {cikti}")


if __name__ == "__main__":
    try:
        from google.colab import files
    except ImportError:
        yaz(gunluk_topla(sys.argv[1]))
    else:
        secilen = files.upload()
        yaz(gunluk_topla(next(iter(secilen))))
        files.download("adimlar.csv")
