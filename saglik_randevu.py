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


def tarih_dogrula(tarih_str):
    try:
        datetime.strptime(tarih_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def saat_dogrula(saat_str):
    try:
        saat_obj = datetime.strptime(saat_str, "%H:%M")
        return saat_obj.minute == 0
    except ValueError:
        return False


def cakisma_var_mi(randevular, tarih, saat):
    for r in randevular:
        if r.tarih == tarih and r.saat == saat and r.durum == "Aktif":
            return True
    return False


def randevu_ekle(randevular):
    print("\n--- YENİ RANDEVU EKLE ---")
    musteri_adi = input("Müşteri Adı Soyadı: ").strip()
    if not musteri_adi:
        print("[HATA] Müşteri adı boş bırakılamaz!")
        return

    tarih = input("Tarih (YYYY-AA-GG, örn: 2026-12-15): ").strip()
    if not tarih_dogrula(tarih):
        print("[HATA] Geçersiz tarih formatı! Lütfen YYYY-AA-GG şeklinde girin.")
        return

    saat = input("Saat (SS:00 tam saat, örn: 14:00): ").strip()
    if not saat_dogrula(saat):
        print("[HATA] Geçersiz saat! Her randevu 1 saat sürer, tam saat girin (örn: 10:00).")
        return

    if cakisma_var_mi(randevular, tarih, saat):
        print(f"[UYARI] {tarih} tarihinde saat {saat} için zaten aktif bir randevu mevcut!")
        return

    print("\nHizmet Seçiniz:")
    for kod, bilgi in HIZMETLER.items():
        print(f"  {kod}. {bilgi['ad']} ({bilgi['fiyat']:.2f} TL)")

    secim = input("Hizmet Numarası: ").strip()
    if secim not in HIZMETLER:
        print("[HATA] Geçersiz hizmet seçimi!")
        return

    secilen_hizmet = HIZMETLER[secim]
    yeni_id = max([r.kayit_id for r in randevular], default=0) + 1

    yeni_randevu = Randevu(
        kayit_id=yeni_id,
        musteri_adi=musteri_adi,
        tarih=tarih,
        saat=saat,
        hizmet_adi=secilen_hizmet["ad"],
        ucret=secilen_hizmet["fiyat"],
        maliyet=secilen_hizmet["maliyet"],
        durum="Aktif",
    )

    randevular.append(yeni_randevu)
    verileri_kaydet(randevular)
    print(f"[BAŞARILI] Randevu oluşturuldu: {yeni_randevu}")


def randevulari_listele(randevular):
    print("\n--- TÜM RANDEVULAR ---")
    if not randevular:
        print("Kayıtlı randevu bulunmamaktadır.")
        return

    for r in randevular:
        print(r)


def randevu_ara(randevular):
    print("\n--- MÜŞTERİ ADINA GÖRE RANDEVU ARA ---")
    aranan = input("Aranacak müşteri adı: ").strip().lower()
    if not aranan:
        print("[HATA] Arama metni boş olamaz.")
        return

    bulunanlar = [r for r in randevular if aranan in r.musteri_adi.lower()]
    if not bulunanlar:
        print(f"'{aranan}' ile eşleşen randevu bulunamadı.")
    else:
        print(f"\n{len(bulunanlar)} adet kayıt bulundu:")
        for r in bulunanlar:
            print(r)


def randevu_durum_guncelle(randevular, yeni_durum):
    baslik = "RANDEVU İPTAL ET" if yeni_durum == "İptal" else "RANDEVU TAMAMLA"
    print(f"\n--- {baslik} ---")

    aktifler = [r for r in randevular if r.durum == "Aktif"]
    if not aktifler:
        print("İşlem yapılabilecek aktif randevu bulunmuyor.")
        return

    for r in aktifler:
        print(r)

    try:
        hedef_id = int(input("\nİşlem yapılacak Randevu ID numarasını girin: ").strip())
        if hedef_id <= 0:
            print("[HATA] ID numarası pozitif bir tam sayı olmalıdır!")
            return
    except ValueError:
        print("[HATA] Lütfen geçerli bir sayısal ID girin!")
        return

    for r in randevular:
        if r.kayit_id == hedef_id:
            if r.durum != "Aktif":
                print(f"[UYARI] Bu randevu zaten '{r.durum}' durumunda.")
                return
            r.durum = yeni_durum
            verileri_kaydet(randevular)
            print(f"[BAŞARILI] {hedef_id} ID'li randevu '{yeni_durum}' olarak güncellendi.")
            return

    print(f"[HATA] {hedef_id} ID'li randevu bulunamadı.")


def gelir_kar_hesapla(randevular):
    print("\n--- GELİR, KÂR VE HİZMET ANALİZİ ---")
    tamamlananlar = [r for r in randevular if r.durum == "Tamamlandı"]

    if not tamamlananlar:
        print("Henüz tamamlanmış bir randevu bulunmadığı için hesaplama yapılamıyor.")
        return

    ucretler_dizisi = np.array([r.ucret for r in tamamlananlar], dtype=float)
    maliyetler_dizisi = np.array([r.maliyet for r in tamamlananlar], dtype=float)

    toplam_gelir = float(np.sum(ucretler_dizisi))
    toplam_maliyet = float(np.sum(maliyetler_dizisi))
    net_kar = toplam_gelir - toplam_maliyet
    kar_yuzdesi = (net_kar / toplam_gelir) * 100 if toplam_gelir > 0 else 0.0
    ortalama_ucret = float(np.mean(ucretler_dizisi))

    print(f"Tamamlanan Randevu Sayısı : {len(tamamlananlar)}")
    print(f"Toplam Gelir (Ciro)       : {toplam_gelir:.2f} TL")
    print(f"Toplam Maliyet            : {toplam_maliyet:.2f} TL")
    print(f"Net Kâr                   : {net_kar:.2f} TL")
    print(f"Kâr Yüzdesi (Marj)        : %{kar_yuzdesi:.2f}")
    print(f"Ortalama Hizmet Ücreti    : {ortalama_ucret:.2f} TL (NumPy)")

    df = pd.DataFrame([r.sozluge_cevir() for r in tamamlananlar])
    df["kar"] = df["ucret"] - df["maliyet"]

    ozet_tablo = (
        df.groupby("hizmet_adi")
        .agg(
            Tamamlanan_Adet=("kayit_id", "count"),
            Toplam_Gelir_TL=("ucret", "sum"),
            Toplam_Kar_TL=("kar", "sum"),
        )
        .reset_index()
    )
    ozet_tablo["Kar_Yuzdesi"] = (
        (ozet_tablo["Toplam_Kar_TL"] / ozet_tablo["Toplam_Gelir_TL"]) * 100
    ).round(2)
    ozet_tablo.rename(columns={"hizmet_adi": "Hizmet Türü"}, inplace=True)

    print("\n--- HİZMET TÜRLERİNE GÖRE DAĞILIM (PANDAS) ---")
    print(ozet_tablo.to_string(index=False))


def menu():
    randevular = verileri_yukle()

    while True:
        print("\n==============================================")
        print("   SAĞLIKLI YAŞAM KOMPLEKSİ RANDEVU SİSTEMİ")
        print("==============================================")
        print("1. Randevu Ekle")
        print("2. Randevuları Listele")
        print("3. Randevu Ara (Müşteri Adına Göre)")
        print("4. Randevu İptal Et")
        print("5. Randevu Tamamla")
        print("6. Gelir / Kâr Hesapla (NumPy & Pandas)")
        print("0. Çıkış")
        print("----------------------------------------------")

        secim = input("Seçiminiz: ").strip()

        if secim == "1":
            randevu_ekle(randevular)
        elif secim == "2":
            randevulari_listele(randevular)
        elif secim == "3":
            randevu_ara(randevular)
        elif secim == "4":
            randevu_durum_guncelle(randevular, "İptal")
        elif secim == "5":
            randevu_durum_guncelle(randevular, "Tamamlandı")
        elif secim == "6":
            gelir_kar_hesapla(randevular)
        elif secim == "0":
            print("Veriler kaydedildi. Programdan çıkılıyor...")
            break
        else:
            print("[HATA] Geçersiz menü seçimi! Lütfen 0-6 arasında bir değer girin.")


if __name__ == "__main__":
    menu()