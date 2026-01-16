# SauceDemo UI Test Automation Project

Bu proje, **SauceDemo** web sitesi üzerinde  
**Python**, **Selenium WebDriver**, **Pytest** ve **Page Object Model (POM)** kullanılarak geliştirilmiş bir **UI test otomasyon** projesidir.

Temel e-ticaret senaryoları üzerinden **pozitif** ve **negatif** testler gerçekleştirilmiştir.

---

## 🚀 Kullanılan Teknolojiler

- Python
- Selenium WebDriver
- Pytest
- Page Object Model (POM)
- Git & GitHub

---

## 🧠 Page Object Model (POM) Yaklaşımı

Bu projede **Page Object Model** mimarisi uygulanmıştır.

- Web sayfaları ayrı Page class’lar ile temsil edilir
- Locator’lar ve sayfa metotları Page dosyalarında tutulur
- Test dosyaları yalnızca senaryo içerir

Bu yaklaşım sayesinde:
- Kod tekrarları azaltılır
- Testler daha okunabilir olur
- Bakım ve geliştirme kolaylaşır

---

## ✅ Test Senaryoları

### 🔹 Başarılı Login
- Doğru kullanıcı adı ve şifre ile giriş yapılır
- Login işleminin başarılı olduğu doğrulanır

### 🔹 Başarısız Login
- Yanlış kullanıcı adı ve şifre ile giriş yapılır
- Hata mesajının ekranda göründüğü assert edilir

### 🔹 Ürünü Sepete Ekleme
- Login sonrası ürün sepete eklenir
- Sepette ürün bulunduğu kontrol edilir

---