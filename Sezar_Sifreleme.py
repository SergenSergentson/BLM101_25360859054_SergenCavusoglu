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
        super().__init__()
        self.setWindowTitle("PySide6 Düzen Örneği")
        self.resize(1200, 700)

        genel_font = QFont("Segoe UI", 14)
        liste_font = QFont("Segoe UI", 15, QFont.Weight.Bold)

        ana_duzen = QHBoxLayout(self)
        ana_duzen.setSpacing(16)
        ana_duzen.setContentsMargins(20, 20, 20, 20)    

        sol_duzen = QVBoxLayout()
        sol_duzen.setSpacing(12)

        self.sol_metin = QPlainTextEdit()
        self.sol_metin.setFont(genel_font)
        self.sol_metin.setPlaceholderText("Sifrelenecek Metin Giriniz...")

        self.sol_buton = QPushButton("Sifrele Ve Yazdir")
        self.sol_buton.setFont(genel_font)
        self.sol_buton.setMinimumHeight(50)

        sol_duzen.addWidget(self.sol_metin)
        sol_duzen.addWidget(self.sol_buton)


        self.alfabe_listesi = QListWidget()
        self.alfabe_listesi.setFont(liste_font)
        self.alfabe_listesi.setFixedWidth(110)
        self.alfabe_listesi.setSpacing(4)

        for harf in string.ascii_uppercase:
            item = QListWidgetItem(harf)
            item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            self.alfabe_listesi.addItem(item)

       
        sag_duzen = QVBoxLayout()
        sag_duzen.setSpacing(12)

        self.sag_metin = QPlainTextEdit()
        self.sag_metin.setFont(genel_font)
        self.sag_metin.setPlaceholderText("Sifreli metini giriniz...")

        self.sag_buton = QPushButton("Cozumle")
        self.sag_buton.setFont(genel_font)
        self.sag_buton.setMinimumHeight(50)

        sag_duzen.addWidget(self.sag_metin)
        sag_duzen.addWidget(self.sag_buton)

        ana_duzen.addLayout(sol_duzen, stretch=1)
        ana_duzen.addWidget(self.alfabe_listesi, stretch=0)
        ana_duzen.addLayout(sag_duzen, stretch=1)

        self.sol_buton.clicked.connect(self.sol_buton_islevi)
        self.sag_buton.clicked.connect(self.sag_buton_islevi)

    def sol_buton_islevi(self):
        girilen_metin = self.sol_metin.toPlainText()
        secili_oge = self.alfabe_listesi.currentItem()
        secili_harf = secili_oge.text() if secili_oge else "Yok"
        sonuc=""
        
        for c in girilen_metin:

            if c is not " ":

                
                sira = (ord(secili_harf) - ord('A') +1 ) %26
            

                sonuc  += (chr(ord(c) + sira) )
            else :
                sonuc+= " "     

        

        
        
        self.sag_metin.setPlainText(sonuc)
        self.sol_metin.setPlainText("")

    def sag_buton_islevi(self):
        girilen_metin = self.sag_metin.toPlainText()
        secili_oge = self.alfabe_listesi.currentItem()
        secili_harf = secili_oge.text() if secili_oge else "Yok"
        sonuc=""
        
        for c in girilen_metin:

            if c is not " ":
                sira = (ord(secili_harf) - ord('A') +1 ) %26
            

                sonuc  += (chr(ord(c) - sira) )
            else :
                sonuc+= " "

        

        
        self.sol_metin.setPlainText(sonuc)
        self.sag_metin.setPlainText("")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    pencere = MainWindow()
    pencere.show()
    sys.exit(app.exec())
