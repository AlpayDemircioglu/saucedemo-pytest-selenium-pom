import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By


class ProductPage:

    # LOCATERLAR
    sepete_ekle_butonu_locater = (By.ID , "add-to-cart-sauce-labs-backpack")
    sepetteki_urun_sayisi_locater = (By.CLASS_NAME , "shopping_cart_badge")

    def __init__(self, driver):
        self.driver = driver

    def urun_ekleme(self):
        self.driver.find_element(*self.sepete_ekle_butonu_locater).click()

    def sepetteki_urun_sayisi(self):
        return self.driver.find_element(*self.sepetteki_urun_sayisi_locater).text




