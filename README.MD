# Sağlıklı Yaşam Kompleksi - Randevu ve Gelir Takip Sistemi

Bu proje, **İleri Yazılım Teknikleri** dersi kapsamında Python kullanılarak geliştirilmiş terminal tabanlı bir randevu ve finansal analiz uygulamasıdır.

## Özellikler
- **Randevu Yönetimi:** Yeni randevu ekleme, listeleme, müşteri adına göre arama, iptal etme ve tamamlama.
- **Çakışma Kontrolü:** Aynı gün ve aynı saat diliminde (her randevu 1 saatlik dilim olarak kabul edilir) birden fazla aktif randevu oluşturulmasını engeller.
- **Veri Kalıcılığı (JSON):** Tüm kayıtlar `randevular.json` dosyasında saklanır. İlk çalıştırmada 20 adet örnek kayıt otomatik oluşturulur.
- **Finansal Analiz (NumPy & Pandas):**
  - Tamamlanan hizmetlerden elde edilen toplam gelir, net kâr, kâr yüzdesi ve **NumPy** ile ortalama hizmet ücreti hesaplanır.
  - **Pandas** kullanılarak hizmet türlerine göre tamamlanan randevu sayıları, gelir ve kâr dağılımı tablo halinde raporlanır.

## Kurulum ve Çalıştırma

1. Gerekli kütüphaneleri yükleyin:
```bash
pip install numpy pandas