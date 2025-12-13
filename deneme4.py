from abc import ABC, abstractmethod

# ----------------------------------------------------------------------
# 1. Sistem Kayıtçısı (Singleton Pattern)
# ----------------------------------------------------------------------

# Python'da Singleton'ı implemente etmenin yaygın yolu bir mixin veya 
# __new__ metodunu kullanmaktır. Burada, daha OOP yaklaşımı olan __new__ kullanıldı.
class SistemKayitci:
    """
    UML: SistemKayitci (Singleton). Uygulama genelinde tek bir örneği olan kayıt sistemi.
    """
    _ornek = None # Statik alan
    
    def __new__(cls, *args, **kwargs):
        """UML: Gizli Kurucu (Tekil örneği garanti eder)"""
        if cls._ornek is None:
            cls._ornek = super(SistemKayitci, cls).__new__(cls)
            cls._ornek.dosyaKonumu = "uygulama_kayitlari.log"
            print(f"[Singleton] SistemKayitci başlatıldı. Konum: {cls._ornek.dosyaKonumu}")
        return cls._ornek

    @classmethod
    def OrnekGetir(cls):
        """UML: OrnekGetir() [statik]. Tekil örneği döndürür."""
        if cls._ornek is None:
            # __new__ metodu çağrılır
            SistemKayitci() 
        return cls._ornek
    
    # UML: TekDosyaKonumu(SistemKayitci [statik]): void (Non-statik olarak uygulandı)
    def TekDosyaKonumu(self, yeni_konum: str):
        self.dosyaKonumu = yeni_konum

    # UML: Kaydet(mesaj: metin): void
    def Kaydet(self, mesaj: str):
        import datetime
        simdi = datetime.datetime.now().strftime("%H:%M:%S")
        print(f"[LOG - {simdi}] {mesaj}")
        # Gerçek uygulamada buraya dosya yazma kodu gelir.

# ----------------------------------------------------------------------
# 2. Fiyat Stratejisi (Strategy Pattern)
# ----------------------------------------------------------------------

class IFiyatStratejisi(ABC):
    """
    UML: IFiyatStratejisi (Arayüz/Abstract Base Class)
    """
    @abstractmethod
    def fiyat_hesapla(self, tutar: float) -> float:
        """UML: fiyatHesapla(tutar: çift): çift"""
        pass

class NormalStrateji(IFiyatStratejisi):
    """
    UML: NormalStrateji
    """
    def fiyat_hesapla(self, tutar: float) -> float:
        return tutar

class OgrenciStratejisi(IFiyatStratejisi):
    """
    UML: OgrenciStratejisi
    """
    def fiyat_hesapla(self, tutar: float) -> float:
        # %10 indirim
        return tutar * 0.90

# ----------------------------------------------------------------------
# 3. Ödeme Yöntemi (Strategy Pattern)
# ----------------------------------------------------------------------

class IOdemeYontemi(ABC):
    """
    UML: IOdemeYontemi (Arayüz/Abstract Base Class)
    """
    @abstractmethod
    def odeme_yap(self, tutar: float):
        """UML: odemeYap(tutar: çift): void"""
        pass

class KrediKartiOdeme(IOdemeYontemi):
    """
    UML: KrediKartiOdeme
    """
    def __init__(self, kart_numarasi: str, son_kullanma_tarihi: str):
        # UML: kartNumarasi: metin, sonKullanmaTarihi: metin
        self.kart_numarasi = kart_numarasi
        self.son_kullanma_tarihi = son_kullanma_tarihi

    def odeme_yap(self, tutar: float):
        print(f"[Kredi Kartı] {tutar:.2f} TL tutar ödendi. Kart No Sonu: {self.kart_numarasi[-4:]}")

class PayPalOdeme(IOdemeYontemi):
    """
    UML: PayPalOdeme
    """
    def __init__(self, eposta: str):
        # UML: eposta: metin
        self.eposta = eposta

    def odeme_yap(self, tutar: float):
        print(f"[PayPal] {tutar:.2f} TL tutar ödendi. Kullanıcı E-posta: {self.eposta}")

# ----------------------------------------------------------------------
# 4. Ödeme Fabrikası (Factory Pattern)
# ----------------------------------------------------------------------

class OdemeFabrikasi:
    """
    UML: OdemeFabrikasi
    """
    def odeme_yontemi_olustur(self, tip: str, veri: str) -> IOdemeYontemi:
        """UML: OdemeYontemiOlustur(tip: metin): IOdemeYontemi"""
        tip = tip.lower()
        if tip == "kredikarti":
            # Veri = Kart Numarası. Son kullanma tarihi varsayılan verildi.
            return KrediKartiOdeme(veri, "12/25") 
        elif tip == "paypal":
            # Veri = E-posta adresi.
            return PayPalOdeme(veri)
        else:
            raise ValueError(f"Geçersiz ödeme yöntemi tipi: {tip}")

# ----------------------------------------------------------------------
# 5. Ödeme Bağlamı (Context)
# ----------------------------------------------------------------------

class OdemeBaglami:
    """
    UML: OdemeBaglami. Ödeme işlemini yöneten ana bağlam sınıfı.
    """
    def __init__(self):
        # UML: anlikTutar: çift
        self.anlik_tutar: float = 0.0
        
        # UML: fiyatStratejisi: IFiyatStratejisi, odemeYontemi: IOdemeYontemi
        self.fiyat_stratejisi: IFiyatStratejisi = NormalStrateji() # Varsayılan olarak normal
        self.odeme_yontemi: IOdemeYontemi = None
        
        # UML: SistemKayitci kullanır
        self.kayitci: SistemKayitci = SistemKayitci.OrnekGetir() 
        self.kayitci.Kaydet("Yeni OdemeBaglami bağlamı oluşturuldu.")

    def strateji_ayarla(self, strateji: IFiyatStratejisi):
        """UML: stratejiAyarla(strateji: IFiyatStratejisi): void"""
        self.fiyat_stratejisi = strateji
        self.kayitci.Kaydet(f"Fiyat stratejisi ayarlandı: {strateji.__class__.__name__}")

    def odeme_isle(self, toplam: float, odeme_tipi: str, odeme_bilgisi: str):
        """UML: odemeIsle(toplam: çift, odemeTipi: metin): void"""
        
        # 1. Fiyatı Hesapla (Fiyat Stratejisi Kullanımı)
        self.anlik_tutar = self.fiyat_stratejisi.fiyat_hesapla(toplam)
        self.kayitci.Kaydet(f"Başlangıç tutarı: {toplam:.2f}. Hesaplanan son tutar: {self.anlik_tutar:.2f}")

        # 2. Ödeme Yöntemini Oluştur (Fabrika Kullanımı)
        fabrika = OdemeFabrikasi() 
        
        try:
            self.odeme_yontemi = fabrika.odeme_yontemi_olustur(odeme_tipi, odeme_bilgisi)
            self.kayitci.Kaydet(f"{self.odeme_yontemi.__class__.__name__} yöntemi oluşturuldu.")

            # 3. Ödemeyi Yap (Ödeme Yöntemi Stratejisi Kullanımı)
            self.odeme_yontemi.odeme_yap(self.anlik_tutar)
            self.kayitci.Kaydet("Ödeme işlemi başarıyla tamamlandı.")
        
        except ValueError as ex:
            self.kayitci.Kaydet(f"HATA: Ödeme yöntemi oluşturulamadı. {ex}")


# ----------------------------------------------------------------------
# KULLANIM ÖRNEĞİ
# ----------------------------------------------------------------------

if __name__ == "__main__":
    # 1. Ödeme Bağlamını oluştur
    odeme_islemi = OdemeBaglami()
    
    print("\n--- Örnek 1: Normal Kullanıcı, Kredi Kartı ---")
    # NormalStrateji varsayılan olarak ayarlı
    odeme_islemi.odeme_isle(
        toplam=100.0, 
        odeme_tipi="kredikarti", 
        odeme_bilgisi="4111222233334444" # Kart No
    )

    # 2. Öğrenci stratejisine geçiş yap
    odeme_islemi.strateji_ayarla(OgrenciStratejisi())

    print("\n--- Örnek 2: Öğrenci Kullanıcı, PayPal (%10 indirim) ---")
    odeme_islemi.odeme_isle(
        toplam=100.0, 
        odeme_tipi="paypal", 
        odeme_bilgisi="ogrenci@university.edu" # E-posta
    )

    print("\n--- Örnek 3: Sistem Kayıtçısının Tek Örnek Olduğunu Kanıtlama ---")
    kayitci_a = SistemKayitci.OrnekGetir()
    kayitci_b = SistemKayitci.OrnekGetir()
    print(f"kayitci_a ile kayitci_b aynı nesne mi? {kayitci_a is kayitci_b}")