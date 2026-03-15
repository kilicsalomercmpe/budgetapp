import requests
import pandas as pd
import os
from datetime import datetime, timedelta
import time
import json

class AlphaVantageFetcher:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://www.alphavantage.co/query"
        self.data_dir = "currency_data"
        self.cache_file = os.path.join(self.data_dir, "api_cache.json")
        self.rate_limit = 5  # API calls per minute
        self.last_call_time = 0
        
        # Veri klasörünü oluştur
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)
            print(f"'{self.data_dir}' klasörü oluşturuldu.")
        
        # Cache dosyasını yükle veya oluştur
        self.cache = self.load_cache()
        
        # Parite bilgilerini tanımla
        self.currency_pairs = {
            "USD_TRY": {"from": "USD", "to": "TRY", "description": "USD/TRY"},
            "EUR_TRY": {"from": "EUR", "to": "TRY", "description": "EUR/TRY"},
            "GBP_TRY": {"from": "GBP", "to": "TRY", "description": "GBP/TRY"},
            "EUR_USD": {"from": "EUR", "to": "USD", "description": "EUR/USD"},
            "USD_JPY": {"from": "USD", "to": "JPY", "description": "USD/JPY"},
            # Yeni eklenen pariteler
            "GBP_USD": {"from": "GBP", "to": "USD", "description": "GBP/USD"},
            "EUR_GBP": {"from": "EUR", "to": "GBP", "description": "EUR/GBP"},
            "USD_AUD": {"from": "USD", "to": "AUD", "description": "USD/AUD"},
            # Türkiye ile ilgili yeni pariteler
            "CHF_TRY": {"from": "CHF", "to": "TRY", "description": "CHF/TRY"},  # İsviçre Frangı/TL
            "RUB_TRY": {"from": "RUB", "to": "TRY", "description": "RUB/TRY"},  # Rus Rublesi/TL
            "SAR_TRY": {"from": "SAR", "to": "TRY", "description": "SAR/TRY"},  # Suudi Riyali/TL
            "CNY_TRY": {"from": "CNY", "to": "TRY", "description": "CNY/TRY"}   # Çin Yuanı/TL
        }

    def load_cache(self):
        """Cache dosyasını yükle veya yeni oluştur"""
        if os.path.exists(self.cache_file):
            try:
                with open(self.cache_file, 'r') as f:
                    return json.load(f)
            except:
                return {}
        return {}

    def save_cache(self):
        """Cache'i dosyaya kaydet"""
        with open(self.cache_file, 'w') as f:
            json.dump(self.cache, f)

    def respect_rate_limit(self):
        """API rate limit'ini kontrol et"""
        current_time = time.time()
        time_since_last_call = current_time - self.last_call_time
        
        if time_since_last_call < (60 / self.rate_limit):
            sleep_time = (60 / self.rate_limit) - time_since_last_call
            print(f"Rate limit için {sleep_time:.2f} saniye bekleniyor...")
            time.sleep(sleep_time)
        
        self.last_call_time = time.time()

    def get_exchange_rate(self, from_currency, to_currency):
        """Belirli bir parite için döviz kurunu al"""
        pair_key = f"{from_currency}_{to_currency}"
        
        # Cache'de veri var mı kontrol et
        if pair_key in self.cache:
            cache_data = self.cache[pair_key]
            cache_time = datetime.fromisoformat(cache_data['timestamp'])
            
            # Cache'deki veri 1 saatten eski değilse kullan
            if datetime.now() - cache_time < timedelta(hours=1):
                print(f"{pair_key} için cache'den veri kullanılıyor...")
                return cache_data['data']

        # Cache'de veri yoksa veya eskiyse API'den çek
        try:
            self.respect_rate_limit()
            
            params = {
                "function": "CURRENCY_EXCHANGE_RATE",
                "from_currency": from_currency,
                "to_currency": to_currency,
                "apikey": self.api_key
            }
            
            response = requests.get(self.base_url, params=params)
            data = response.json()
            
            if "Realtime Currency Exchange Rate" in data:
                rate = float(data["Realtime Currency Exchange Rate"]["5. Exchange Rate"])
                timestamp = data["Realtime Currency Exchange Rate"]["6. Last Refreshed"]
                
                # Veriyi cache'e kaydet
                self.cache[pair_key] = {
                    'data': rate,
                    'timestamp': datetime.now().isoformat()
                }
                self.save_cache()
                
                return rate
            else:
                print(f"Hata: {data.get('Note', 'Bilinmeyen hata')}")
                return None
                
        except Exception as e:
            print(f"API çağrısı sırasında hata: {e}")
            return None

    def fetch_all_rates(self):
        """Tüm pariteler için verileri çek ve CSV'lere kaydet"""
        print("Döviz verileri çekiliyor...")
        print(f"Toplam {len(self.currency_pairs)} parite için veri çekilecek.")
        print("Cache sistemi aktif - 1 saat içinde tekrar çekilmeyecek.")
        print("-" * 50)
        
        for pair_name, currencies in self.currency_pairs.items():
            print(f"\n{currencies['description']} için veri çekiliyor...")
            
            rate = self.get_exchange_rate(currencies['from'], currencies['to'])
            
            if rate is not None:
                # CSV dosya yolunu oluştur
                csv_path = os.path.join(self.data_dir, f"{pair_name}.csv")
                
                # Veriyi DataFrame'e dönüştür
                df = pd.DataFrame({
                    'Date': [datetime.now().strftime('%Y-%m-%d')],
                    'Close': [rate]
                })
                
                # CSV'ye kaydet
                df.to_csv(csv_path, index=False)
                print(f"✓ {currencies['description']} için CSV dosyası güncellendi")
                print(f"  Güncel kur: {rate:.4f}")
            else:
                print(f"✗ {currencies['description']} için veri alınamadı")
        
        print("\n" + "=" * 50)
        print("İşlem tamamlandı!")
        print(f"Toplam {len(self.currency_pairs)} parite işlendi.")
        print("Not: Cache sistemi sayesinde 1 saat içinde tekrar API çağrısı yapılmayacak.")
        print("=" * 50)

def main():
    # API anahtarınızı buraya girin
    API_KEY = "F5SKV5PK564P1JK0"  # ← Buraya kendi API key'inizi yazın
    
    fetcher = AlphaVantageFetcher(API_KEY)
    fetcher.fetch_all_rates()

if __name__ == "__main__":
    main() 