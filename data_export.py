import csv
import os
from datetime import datetime
import codecs
import glob

class DataExporter:
    def __init__(self):
        self.saved_dir = "saved"
        self.veriler_csv_dir = "veriler_csv"
        self.current_acc_file = "current_acc.txt"
        
        # Gerekli klasörleri oluştur
        if not os.path.exists(self.saved_dir):
            os.makedirs(self.saved_dir)
        if not os.path.exists(self.veriler_csv_dir):
            os.makedirs(self.veriler_csv_dir)

    def get_current_user_info(self):
        """current_acc.txt'den giriş yapan kullanıcının bilgilerini oku"""
        try:
            if not os.path.exists(self.current_acc_file):
                return None, None
            
            user_info = {}
            with open(self.current_acc_file, "r", encoding="utf-8") as f:
                for line in f:
                    if ":" in line:
                        key, value = line.split(":", 1)
                        user_info[key.strip()] = value.strip()
            
            return user_info.get("Username"), user_info.get("FullName")
        except Exception as e:
            print(f"Kullanıcı bilgisi okuma hatası: {str(e)}")
            return None, None

    def get_user_data(self):
        """Giriş yapmış kullanıcının verilerini veriler_csv klasöründen oku"""
        try:
            # Önce current_acc.txt'den giriş yapan kullanıcının bilgilerini al
            username, fullname = self.get_current_user_info()
            
            if not username:
                return [], None, None

            # Doğrudan kullanıcının preferences dosyasını ara
            preferences_file = os.path.join(self.veriler_csv_dir, f"{username}_preferences.csv")
            
            if not os.path.exists(preferences_file):
                return [], username, fullname

            try:
                # CSV dosyasındaki tüm verileri olduğu gibi oku
                with codecs.open(preferences_file, 'r', encoding='utf-8-sig') as f:
                    reader = csv.reader(f)
                    user_data = [row for row in reader if row]  # Boş satırları atla

                if not user_data:
                    return [], username, fullname

                # Verileri olduğu gibi döndür
                return user_data, username, fullname

            except Exception as e:
                print(f"Dosya okuma hatası ({preferences_file}): {str(e)}")
                return [], username, fullname

        except Exception as e:
            print(f"Veri okuma hatası: {str(e)}")
            return [], None, None

    def export_to_csv(self):
        """Verileri CSV formatında kaydet"""
        try:
            user_data, username, fullname = self.get_user_data()
            if not user_data or not username:
                return False, "Kullanıcı verisi bulunamadı veya henüz veri girişi yapılmamış."

            # Dosya adını oluştur
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"budget_data_{username}_{timestamp}.csv"
            filepath = os.path.join(self.saved_dir, filename)

            # CSV dosyasını UTF-8 BOM ile oluştur (Excel için Türkçe karakter desteği)
            with codecs.open(filepath, 'w', encoding='utf-8-sig') as f:
                writer = csv.writer(f)
                # Verileri olduğu gibi yaz
                writer.writerows(user_data)

            return True, f"Verileriniz başarıyla kaydedildi:\n{filename}"
        except Exception as e:
            return False, f"CSV kaydetme hatası: {str(e)}"

    def export_to_txt(self):
        """Verileri TXT formatında kaydet"""
        try:
            user_data, username, fullname = self.get_user_data()
            if not user_data or not username:
                return False, "Kullanıcı verisi bulunamadı veya henüz veri girişi yapılmamış."

            # Dosya adını oluştur
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"budget_data_{username}_{timestamp}.txt"
            filepath = os.path.join(self.saved_dir, filename)

            # TXT dosyasını UTF-8 ile oluştur
            with open(filepath, "w", encoding="utf-8") as f:
                # Her satırı virgülle ayırarak yaz
                for row in user_data:
                    f.write(",".join(row) + "\n")

            return True, f"Verileriniz başarıyla kaydedildi:\n{filename}"
        except Exception as e:
            return False, f"TXT kaydetme hatası: {str(e)}" 