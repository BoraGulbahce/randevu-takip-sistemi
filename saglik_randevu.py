import json
import os
from datetime import datetime
import numpy as np
import pandas as pd

DOSYA_ADI = "randevular.json"

HIZMETLER = {
    "1": {"ad": "Klasik Masaj", "fiyat": 1200.0, "maliyet": 400.0},
    "2": {"ad": "Cilt Bakımı", "fiyat": 1500.0, "maliyet": 550.0},
    "3": {"ad": "Sauna & Spa", "fiyat": 800.0, "maliyet": 200.0},
    "4": {"ad": "Diyetisyen Görüşmesi", "fiyat": 1000.0, "maliyet": 150.0},
    "5": {"ad": "Pilates Seansı", "fiyat": 900.0, "maliyet": 250.0},
}


class TemelKayit:
    def __init__(self, kayit_id, musteri_adi, tarih, saat):
        self.kayit_id = int(kayit_id)
        self.musteri_adi = str(musteri_adi)
        self.tarih = str(tarih)
        self.saat = str(saat)

    def ozet_bilgi(self):
        return f"[{self.kayit_id}] {self.musteri_adi} - {self.tarih} {self.saat}"


class Randevu(TemelKayit):
    def __init__(
        self,
        kayit_id,
        musteri_adi,
        tarih,
        saat,
        hizmet_adi,
        ucret,
        maliyet,
        durum="Aktif",
    ):
        super().__init__(kayit_id, musteri_adi, tarih, saat)
        self.hizmet_adi = str(hizmet_adi)
        self.ucret = float(ucret)
        self.maliyet = float(maliyet)
        self.durum = str(durum)

    def sozluge_cevir(self):
        return {
            "kayit_id": self.kayit_id,
            "musteri_adi": self.musteri_adi,
            "tarih": self.tarih,
            "saat": self.saat,
            "hizmet_adi": self.hizmet_adi,
            "ucret": self.ucret,
            "maliyet": self.maliyet,
            "durum": self.durum,
        }

    @classmethod
    def sozlukten_olustur(cls, veri):
        return cls(
            kayit_id=int(veri["kayit_id"]),
            musteri_adi=veri["musteri_adi"],
            tarih=veri["tarih"],
            saat=veri["saat"],
            hizmet_adi=veri["hizmet_adi"],
            ucret=float(veri["ucret"]),
            maliyet=float(veri["maliyet"]),
            durum=veri.get("durum", "Aktif"),
        )

    def __str__(self):
        return (
            f"{super().ozet_bilgi()} | Hizmet: {self.hizmet_adi:<20} | "
            f"Ücret: {self.ucret:>7.2f} TL | Durum: {self.durum}"
        )


def ornek_veri_olustur():
    ornek_liste = [
        (1, "Ahmet Yılmaz", "2026-12-01", "10:00", "Klasik Masaj", 1200, 400, "Tamamlandı"),
        (2, "Zeynep Kaya", "2026-12-01", "11:00", "Cilt Bakımı", 1500, 550, "Tamamlandı"),
        (3, "Mehmet Demir", "2026-12-01", "14:00", "Sauna & Spa", 800, 200, "Tamamlandı"),
        (4, "Elif Şahin", "2026-12-02", "09:00", "Pilates Seansı", 900, 250, "Tamamlandı"),
        (5, "Caner Aydın", "2026-12-02", "13:00", "Diyetisyen Görüşmesi", 1000, 150, "İptal"),
        (6, "Selin Yıldız", "2026-12-03", "10:00", "Cilt Bakımı", 1500, 550, "Tamamlandı"),
        (7, "Burak Çelik", "2026-12-03", "15:00", "Klasik Masaj", 1200, 400, "Tamamlandı"),
        (8, "Deniz Arslan", "2026-12-04", "11:00", "Sauna & Spa", 800, 200, "Tamamlandı"),
        (9, "Merve Koç", "2026-12-04", "16:00", "Pilates Seansı", 900, 250, "Tamamlandı"),
        (10, "Emre Kurt", "2026-12-05", "10:00", "Diyetisyen Görüşmesi", 1000, 150, "Tamamlandı"),
        (11, "Ayşe Özkan", "2026-12-05", "12:00", "Klasik Masaj", 1200, 400, "İptal"),
        (12, "Kerem Polat", "2026-12-06", "14:00", "Cilt Bakımı", 1500, 550, "Tamamlandı"),
        (13, "İrem Aksoy", "2026-12-07", "09:00", "Sauna & Spa", 800, 200, "Tamamlandı"),
        (14, "Onur Doğan", "2026-12-08", "11:00", "Pilates Seansı", 900, 250, "Tamamlandı"),
        (15, "Gamze Tekin", "2026-12-09", "15:00", "Diyetisyen Görüşmesi", 1000, 150, "Tamamlandı"),
        (16, "Tolga Yavuz", "2026-12-10", "10:00", "Klasik Masaj", 1200, 400, "Tamamlandı"),
        (17, "Buse Erdem", "2026-12-12", "13:00", "Cilt Bakımı", 1500, 550, "Aktif"),
        (18, "Kaan Güler", "2026-12-12", "14:00", "Sauna & Spa", 800, 200, "Aktif"),
        (19, "Melis Bulut", "2026-12-13", "11:00", "Pilates Seansı", 900, 250, "Aktif"),
        (20, "Arda Keskin", "2026-12-14", "16:00", "Klasik Masaj", 1200, 400, "Aktif"),
    ]
    randevular = [Randevu(*veri) for veri in ornek_liste]
    verileri_kaydet(randevular)
    return randevular


def verileri_yukle():
    if not os.path.exists(DOSYA_ADI) or os.path.getsize(DOSYA_ADI) == 0:
        return ornek_veri_olustur()

    try:
        with open(DOSYA_ADI, "r", encoding="utf-8") as dosya:
            ham_veri = json.load(dosya)
            if not isinstance(ham_veri, list) or len(ham_veri) == 0:
                return ornek_veri_olustur()
            return [Randevu.sozlukten_olustur(item) for item in ham_veri]
    except (json.JSONDecodeError, KeyError, ValueError, TypeError, IOError) as hata:
        print(f"[UYARI] Dosya bozuk veya okunamadı ({hata}). Örnek veriler yeniden yükleniyor...")
        return ornek_veri_olustur()


def verileri_kaydet(randevular):
    try:
        with open(DOSYA_ADI, "w", encoding="utf-8") as dosya:
            json.dump(
                [r.sozluge_cevir() for r in randevular],
                dosya,
                ensure_ascii=False,
                indent=4,
            )
    except IOError as hata:
        print(f"[HATA] Veriler kaydedilemedi: {hata}")