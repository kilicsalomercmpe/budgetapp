from alpha_vantage.foreignexchange import ForeignExchange
import pandas as pd
import os
from datetime import datetime, timedelta
import time

# Alpha Vantage API anahtarı
API_KEY = 'R3QW83PR0NKG6FDJ'  # Alpha Vantage'dan alınacak API anahtarı

# En çok kullanılan 10 parite (Türkiye piyasası için)
POPULAR_PAIRS = [
    'USDTRY',  # Dolar/TL
    'EURTRY',  # Euro/TL
    'GBPTRY',  # Sterlin/TL
    'EURUSD',  # Euro/Dolar
    'GBPUSD',  # Sterlin/Dolar
    'USDJPY',  # Dolar/Yen
    'XAUUSD',  # Altın/Dolar
    'BTCUSD',  # Bitcoin/Dolar
    'USDCHF',  # Dolar/İsviçre Frangı
    'AUDUSD'   # Avustralya Doları/Dolar
]

def get_forex_data():
    """
    Alpha Vantage API kullanarak parite verilerini çeker ve CSV dosyalarına kaydeder.
    """
    # API istemcisini oluştur
    forex = ForeignExchange(key=API_KEY, output_format='pandas')
    
    # CSV dosyalarının kaydedileceği dizin
    csv_dir = 'parite_csv'
    if not os.path.exists(csv_dir):
        os.makedirs(csv_dir)
    
    # Her parite için veri çek
    for pair in POPULAR_PAIRS:
        try:
            # Pariteyi USD bazlı hale getir
            from_currency = pair[:3]
            to_currency = pair[3:]
            
            # Günlük verileri çek
            data, meta_data = forex.get_currency_exchange_daily(
                from_symbol=from_currency,
                to_symbol=to_currency,
                outputsize='compact'
            )
            
            # Veriyi düzenle
            data.columns = ['open', 'high', 'low', 'close']
            data.index.name = 'date'
            
            # CSV dosyasına kaydet
            filename = os.path.join(csv_dir, f'{pair}_daily.csv')
            data.to_csv(filename)
            
            print(f"{pair} verisi başarıyla kaydedildi.")
            
            # API limit aşımını önlemek için bekleme
            time.sleep(12)  # Alpha Vantage ücretsiz API limiti: 5 istek/dakika
            
        except Exception as e:
            print(f"{pair} için veri çekilirken hata oluştu: {str(e)}")
            continue

if __name__ == "__main__":
    get_forex_data() 