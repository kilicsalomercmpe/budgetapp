import pandas as pd
import os
from datetime import datetime
import json

class CurrencyData:
    def __init__(self):
        self.csv_dir = 'currency_data'
        self.parite_listesi = [
            'USD_TRY', 'EUR_TRY', 'GBP_TRY', 'CHF_TRY',  # TL pariteleri
            'RUB_TRY', 'SAR_TRY', 'CNY_TRY',  # Diğer TL pariteleri
            'EUR_USD', 'GBP_USD', 'USD_JPY',  # Majör pariteler
            'EUR_GBP', 'USD_AUD'  # Diğer pariteler
        ]
        
    def get_parite_verileri(self):
        """
        Tüm paritelerin güncel kapanış değerlerini çeker ve düzenli bir formatta döndürür.
        TL içeren pariteler önce gösterilir.
        """
        parite_verileri = []
        
        if not os.path.exists(self.csv_dir):
            return parite_verileri
            
        for parite in self.parite_listesi:
            try:
                dosya_yolu = os.path.join(self.csv_dir, f'{parite}.csv')
                if os.path.exists(dosya_yolu):
                    df = pd.read_csv(dosya_yolu)
                    if not df.empty:
                        son_veri = df.iloc[0]
                        
                        # Parite bilgilerini oluştur
                        parite_bilgisi = {
                            'parite': parite.replace('_', ''),  # USD_TRY -> USDTRY formatına çevir
                            'son_deger': float(son_veri['Close']),  # Sadece kapanış değeri
                            'tarih': son_veri['date'] if 'date' in son_veri else datetime.now().strftime('%Y-%m-%d'),
                            'gunluk_degisim': 0,  # Değişim verisi olmadığı için 0
                            'is_tl': 'TRY' in parite  # TL içerip içermediğini belirten flag
                        }
                        parite_verileri.append(parite_bilgisi)
            except Exception as e:
                print(f"{parite} verisi okunurken hata: {str(e)}")
                continue
                
        # Önce TL içeren pariteleri, sonra diğerlerini göster
        # Her grup kendi içinde son değere göre sıralanır
        tl_pariteler = [p for p in parite_verileri if p['is_tl']]
        diger_pariteler = [p for p in parite_verileri if not p['is_tl']]
        
        # Her grubu kendi içinde son değere göre sırala
        tl_pariteler.sort(key=lambda x: x['son_deger'], reverse=True)
        diger_pariteler.sort(key=lambda x: x['son_deger'], reverse=True)
        
        # Önce TL pariteleri, sonra diğerlerini birleştir
        return tl_pariteler + diger_pariteler
    
    def get_parite_ozeti(self):
        """
        Parite verilerinin özetini JSON formatında döndürür.
        """
        veriler = self.get_parite_verileri()
        ozet = {
            'son_guncelleme': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'parite_sayisi': len(veriler),
            'pariteler': veriler
        }
        return json.dumps(ozet, indent=2, ensure_ascii=False)
    
    def parite_adi_formatla(self, parite):
        """
        Parite adını daha okunabilir formata çevirir.
        """
        parite_isimleri = {
            'USDTRY': 'Dolar/TL',
            'EURTRY': 'Euro/TL',
            'GBPTRY': 'Sterlin/TL',
            'EURUSD': 'Euro/Dolar',
            'GBPUSD': 'Sterlin/Dolar',
            'USDJPY': 'Dolar/Yen',
            'USDAUD': 'Dolar/Avustralya Doları',
            'EURGBP': 'Euro/Sterlin',
            'CHFTRY': 'İsviçre Frangı/TL',
            # 'RUBTRY': 'Rus Rublesi/TL',
            # 'SARTRY': 'Suudi Riyali/TL',
            'CNYTRY': 'Çin Yuanı/TL'
        }
        return parite_isimleri.get(parite, parite) 