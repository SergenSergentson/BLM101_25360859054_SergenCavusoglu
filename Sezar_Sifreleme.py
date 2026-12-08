import sys
import string
from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QPlainTextEdit,
    QListWidget,
    QListWidgetItem,
    QPushButton,
)
from PySide6.QtGui import QFont
from PySide6.QtCore import Qt


class MainWindow(QWidget):
    def __init__(self):
        super().__init__() # pencere olusturulur
        self.setWindowTitle("Sezar Sifreleme") # PEncere ismi
        self.resize(1200, 700)# pencere boyutu

        genel_font = QFont("Segoe UI", 14)
        liste_font = QFont("Segoe UI", 15, QFont.Weight.Bold)

        # Font secilir ^



        ana_duzen = QHBoxLayout(self)
        ana_duzen.setSpacing(16)
        ana_duzen.setContentsMargins(20, 20, 20, 20)    

        # Nesnelerin duzeni belirlenir ^^



        sol_duzen = QVBoxLayout()
        sol_duzen.setSpacing(12)

        #Sol textbox ve buton duzeni ^^




        self.sol_metin = QPlainTextEdit()
        self.sol_metin.setFont(genel_font)
        self.sol_metin.setPlaceholderText("Sifrelenecek Metin Giriniz...")
        #Sol textbox olusturulur ve fontu secilir ^^



        self.sol_buton = QPushButton("Sifrele Ve Yazdir")
        self.sol_buton.setFont(genel_font)
        self.sol_buton.setMinimumHeight(50)
        # Sol buton olusturulur ve duzenlenir ^^




        sol_duzen.addWidget(self.sol_metin)
        sol_duzen.addWidget(self.sol_buton)

        #SOl buton ve textbox sahneye yerlestiri ^^


        self.alfabe_listesi = QListWidget()
        self.alfabe_listesi.setFont(liste_font)
        self.alfabe_listesi.setFixedWidth(110)
        self.alfabe_listesi.setSpacing(4)

        # Liste olusturulur ve duzenlenir ^^




        for harf in string.ascii_uppercase:
            item = QListWidgetItem(harf)
            item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            self.alfabe_listesi.addItem(item)
        #Listenin ici doldurur listenin ici hizalanir ^^
       
        sag_duzen = QVBoxLayout()
        sag_duzen.setSpacing(12)

        # sag textbox ve buton duzeni ^^



        self.sag_metin = QPlainTextEdit()
        self.sag_metin.setFont(genel_font)
        self.sag_metin.setPlaceholderText("Sifreli metini giriniz...")
        
        self.sag_buton = QPushButton("Cozumle")
        self.sag_buton.setFont(genel_font)
        self.sag_buton.setMinimumHeight(50)

        sag_duzen.addWidget(self.sag_metin)
        sag_duzen.addWidget(self.sag_buton)
        # Sol buton ve text box icin yazdigimiz kod ile ayni ^^^^^
        ana_duzen.addLayout(sol_duzen, stretch=1)
        ana_duzen.addWidget(self.alfabe_listesi, stretch=0)
        ana_duzen.addLayout(sag_duzen, stretch=1)
        #Liste ortama yerlestirilir ve genel ortamin duzenini nasil etkileyecegi girilir

        self.sol_buton.clicked.connect(self.sol_buton_islevi)
        self.sag_buton.clicked.connect(self.sag_buton_islevi)
        #Butonlarin islevleri baglanir ve islevleri yazariz






         # sol_buton_islevi sifreleme ile ilgilenir
    def sol_buton_islevi(self):
        girilen_metin = self.sol_metin.toPlainText()
        secili_oge = self.alfabe_listesi.currentItem()
        secili_harf = secili_oge.text() if secili_oge else "Yok"
        sonuc=""
        #Degiskenler atanir Girilen metin text boxadan cekilir 
        #Listeden secilen oge alinir ve secilen harfe atanir eger secilen oge yosa yok atanir
        # Sonuc bos olusturur ve ustune eklenir
        
        for c in girilen_metin:

            

            if c.isupper():                                                                             

                anahtar = ((ord(c) -ord('A')) + (ord(secili_harf) - ord('A')) + 1  ) %26 + ord('A')

                sonuc  += (chr(anahtar ) )

            elif c.islower():

                anahtar = ((ord(c) -ord('a')) + (ord(secili_harf) - ord('A')) + 1  )%26 + ord('a')
                sonuc  += (chr(anahtar ))


                
            else:
               sonuc+=c     

            # Harfin buyuk olup olmadigi kontrol edildikten sonra secilen harfin alfabedeki sirasina gore Girilen metin 
            # girilen metin sifrelenir ve sonuc degiskeninin icinde toplanir
            

        

        
        
        self.sag_metin.setPlainText(sonuc)
        self.sol_metin.setPlainText("")
        # sag textbox'a yazdirilip sol text box temizlenir

    def sag_buton_islevi(self):
        girilen_metin = self.sag_metin.toPlainText()
        secili_oge = self.alfabe_listesi.currentItem()
        secili_harf = secili_oge.text() if secili_oge else "Yok"
        sonuc=""
        
        for c in girilen_metin:

            if c.isupper():

                anahtar = ((ord(c) - ord('A')) - (ord(secili_harf) - ord('A')) - 1) % 26 + ord('A')
                sonuc += chr(anahtar)

            elif c.islower():

                anahtar = ((ord(c) - ord('a')) - (ord(secili_harf) - ord('A')) - 1) % 26 + ord('a')
                sonuc += chr(anahtar)


                
            else:
               sonuc+=c 
            # Girilen sifreli metin elimde olan anahtara gore desifre edilir ve 
            # elimzeki anahtarin alfabedeki sirasina gore geriye dogru gidilir

        

        
        self.sol_metin.setPlainText(sonuc)
        self.sag_metin.setPlainText("")
        #Temizlenir ve yazdirilir


if __name__ == "__main__":
    app = QApplication(sys.argv)
    pencere = MainWindow()
    pencere.show()
    sys.exit(app.exec())