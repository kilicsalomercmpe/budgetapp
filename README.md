# Budget App

Modern ve kullanıcı dostu bir bütçe yönetim uygulaması.

## Özellikler

- Kullanıcı dostu arayüz
- Gelir ve gider takibi
- Detaylı kategori yönetimi
- Güvenli kullanıcı yönetimi
- CSV tabanlı veri saklama

## Kurulum

1. Python 3.7 veya daha yüksek bir sürüm yükleyin.

2. Gerekli paketleri yükleyin:
```bash
pip install -r requirements.txt
```

3. Roboto fontunu indirin:
   - [Google Fonts](https://fonts.google.com/specimen/Roboto) adresinden Roboto fontunu indirin
   - İndirdiğiniz font dosyalarını (`Roboto-Regular.ttf` ve `Roboto-Bold.ttf`) `fonts` klasörüne kopyalayın

4. Uygulamayı çalıştırın:
```bash
python main.py
```

## Klasör Yapısı

- `fonts/`: Font dosyaları
- `kisi_rumuz_sifre/`: Kullanıcı bilgileri
- `veriler_csv/`: Kullanıcı tercihleri ve bütçe verileri

## Ekranlar

1. **Onboarding**: Uygulama tanıtım ekranı
2. **Kayıt Ol**: Yeni kullanıcı kaydı
3. **Giriş Yap**: Kullanıcı girişi
4. **Tercihler**: Gelir ve gider kategorileri yönetimi
5. **Dashboard**: Ana ekran (geliştirme aşamasında)

## Güvenlik

- Şifreler güvenli bir şekilde saklanır
- Türkçe karakter kontrolü
- Şifre karmaşıklığı kontrolü
- Benzersiz kullanıcı adları

## Lisans

Bu proje MIT lisansı altında lisanslanmıştır. 