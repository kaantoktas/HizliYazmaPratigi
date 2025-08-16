import tkinter as tk
import random
import time


cumleler = [
    "Kaan, kendini geliştirmeye çalışan bir yazılım öğrencisidir.",
    "Java, Python ve JavaScript gibi dilleri sıkça kullanır.",
    "Python programlama dili, temiz ve okunabilir kod yazmaya olanak tanır.",
    "Kodun basitliği ve geniş kütüphane desteği, Python'u popüler kılar."
    "Diğer diller gibi işimizi zorlaştırmaya çalışmaz, kraldır."
    "Araba, Poşet, Yol, Dükkan, Asfalt, Kalem, Fıstık Ezmesi, Fasulye, Bilgisayar."
    "Klavye, Güç Kablosu, HDMI, Çubuk Kraker."
]

class YazmaTesti:
    def __init__(self, ana_pencere):
        self.ana_pencere = ana_pencere
        self.ana_pencere.title("Hızlı Yazma Testi")
        self.ana_pencere.geometry("800x400")
        
        self.baslama_zamani = 0
        
        self.setup_ui()
        self.yeni_cumle_getir()

    def setup_ui(self):
       
        self.bilgi_etiketi = tk.Label(self.ana_pencere, text="Hazır olduğunuzda başlat butonuna tıklayın.", font=("Arial", 14))
        self.bilgi_etiketi.pack(pady=10)

       
        self.cumle_etiketi = tk.Label(self.ana_pencere, text="", font=("Arial", 16), wraplength=700)
        self.cumle_etiketi.pack(pady=10)

        
        self.yazma_alani = tk.Text(self.ana_pencere, height=5, width=80, font=("Arial", 14), state=tk.DISABLED)
        self.yazma_alani.pack(pady=10)
        self.yazma_alani.bind("<KeyRelease>", self.klavye_olayini_yakala)

        
        self.buton_cercevesi = tk.Frame(self.ana_pencere)
        self.buton_cercevesi.pack(pady=10)

        self.baslat_butonu = tk.Button(self.buton_cercevesi, text="Başlat", command=self.baslat, font=("Arial", 12))
        self.baslat_butonu.pack(side=tk.LEFT, padx=10)

        self.sifirla_butonu = tk.Button(self.buton_cercevesi, text="Sıfırla", command=self.sifirla, font=("Arial", 12))
        self.sifirla_butonu.pack(side=tk.LEFT, padx=10)

        
        self.sonuc_etiketi = tk.Label(self.ana_pencere, text="", font=("Arial", 14))
        self.sonuc_etiketi.pack(pady=10)

    def yeni_cumle_getir(self):
        self.secilen_cumle = random.choice(cumleler)
        self.cumle_etiketi.config(text=self.secilen_cumle)
        self.yazma_alani.delete("1.0", tk.END)
        self.sonuc_etiketi.config(text="")

    def baslat(self):
        self.yazma_alani.config(state=tk.NORMAL)
        self.yazma_alani.focus()
        self.baslama_zamani = time.time()
        self.bilgi_etiketi.config(text="Yazmaya başlayın. Yazmayı bitirince 'Sıfırla' butonuna tıklayın.")

    def klavye_olayini_yakala(self, event):
        
        yazilan_metin = self.yazma_alani.get("1.0", tk.END).strip()
        if yazilan_metin == self.secilen_cumle:
            self.bitir()
            
    def bitir(self):
        self.bitis_zamani = time.time()
        gecen_sure = self.bitis_zamani - self.baslama_zamani
        
        yazilan_metin = self.yazma_alani.get("1.0", tk.END).strip()
        
        
        dogru_kelimeler = 0
        tum_kelimeler = len(self.secilen_cumle.split())
        
        orijinal_kelimeler = self.secilen_cumle.split()
        yazilan_kelimeler = yazilan_metin.split()

        for i, kelime in enumerate(yazilan_kelimeler):
            if i < len(orijinal_kelimeler) and kelime == orijinal_kelimeler[i]:
                dogru_kelimeler += 1

       
        dakikadaki_kelime_sayisi = (dogru_kelimeler / gecen_sure) * 60
        dogruluk = (dogru_kelimeler / tum_kelimeler) * 100 if tum_kelimeler > 0 else 0

        self.sonuc_etiketi.config(text=f"Sonuç: WPM = {dakikadaki_kelime_sayisi:.2f}, Doğruluk = {dogruluk:.2f}%")
        self.yazma_alani.config(state=tk.DISABLED)

    def sifirla(self):
        self.yeni_cumle_getir()
        self.yazma_alani.config(state=tk.DISABLED)
        self.bilgi_etiketi.config(text="Hazır olduğunuzda başlat butonuna tıklayın.")
        self.baslat_butonu.config(state=tk.NORMAL)
        self.sonuc_etiketi.config(text="")


if __name__ == "__main__":
    kok = tk.Tk()
    uygulama = YazmaTesti(kok)
    kok.mainloop()