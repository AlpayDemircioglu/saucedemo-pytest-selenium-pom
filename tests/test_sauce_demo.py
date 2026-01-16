import pytest
from selenium import webdriver
from pages.login_page import LoginPage
from pages.product_page import ProductPage


class TestSauceDemo:
    def test_sauce_demo_basarili(self, driver):
        login_page = LoginPage(driver)

        login_page.basarili_giris()

    def test_sauce_demo_basarisiz(self, driver):
        login_page = LoginPage(driver)

        login_page.basarisiz_giris()
        hata_uyarisi = login_page.uyari_mesaji()

        assert "Epic sadface: Username and password do not match any user in this service" in hata_uyarisi


    def test_urun_ekleyip_urun_eklendimi_kontrol(self, driver):
        login_page = LoginPage(driver)
        product_page = ProductPage(driver)

        # KULLANICI BAŞARILI BİR ŞEKİLDE GİRİŞ YAPAR
        login_page.basarili_giris()

        # KULLANICI BİR ADET ÜRÜN SEPETİNE EKLER
        product_page.urun_ekleme()

        # KULLANICININ EKLEDİĞİ BİR ADET ÜRÜN SEPETE EKLENMİŞ Mİ KONTROL
        kontrol = product_page.sepetteki_urun_sayisi()
        assert kontrol == "1"










