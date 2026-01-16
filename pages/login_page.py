import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By


class LoginPage:
    # SABİT KULLANICI BİLGİLERİ

        dogru_kullanici_adi = "standard_user"
        yanlis_kullanici_adi ="asdasd"

        dogru_sifre = "secret_sauce"
        yanlis_sifre = "asdasd"

    # LOCATER BİLGİLERİ
        kullanici_adi_locater = (By.ID ,"user-name")
        sifre_locater = (By.ID , "password")
        login_butonu_locater = (By.ID , "login-button")
        hata_mesaji = (By.CSS_SELECTOR , "h3[data-test='error']")


        def __init__(self, driver):
             self.driver = driver

        def basarili_giris(self):
             self.driver.find_element(*self.kullanici_adi_locater).send_keys(self.dogru_kullanici_adi)

             self.driver.find_element(*self.sifre_locater).send_keys(self.dogru_sifre)

             self.driver.find_element(*self.login_butonu_locater).click()


        def basarisiz_giris(self):
             self.driver.find_element(*self.kullanici_adi_locater).send_keys(self.yanlis_kullanici_adi)

             self.driver.find_element(*self.sifre_locater).send_keys(self.yanlis_sifre)

             self.driver.find_element(*self.login_butonu_locater).click()

        def uyari_mesaji(self):
            return self.driver.find_element(*self.hata_mesaji).text









