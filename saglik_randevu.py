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
    