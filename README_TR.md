# Üniversite öğrencilerinin psikososyal, akademik ve sosyal göstergeleri: Apriori analizi

[Türkçe](README_TR.md) · [English](README.md)

Bu depo, *Üniversite Öğrencilerinin Psikososyal, Akademik ve Sosyal Göstergeleri Arasındaki İlişkisel Örüntülerin Apriori Algoritması ile Analizi* başlıklı makaleye ilişkin Python kodlarını ve arşivlenmiş toplulaştırılmış analiz çıktılarını içerir.

Araştırmada anketin ölçüm yapısının, kategori yaygınlıklarının ve analitik eşiklerin keşifsel birliktelik kurallarını nasıl biçimlendirdiği incelenmektedir. Depo, analizlerin yeniden üretilmesi ve denetlenmesi için hazırlanmıştır; klinik sınıflandırma veya tahmin modeli sunmaz. Makaleyle karşılaştırmayı kolaylaştırmak amacıyla çıktı dosyalarının adları ve sütun adlarının çoğu Türkçe olarak korunmuştur.

## 1. Veri erişimi ve etik konular

Analizlerde aşağıdaki veri setinin ikinci sürümü kullanılmıştır:

Rahman, A. T., & Aziz, M. A. I. (2024). *Dataset for Analyzing University Students’ Behaviour* (Version 2). Mendeley Data. https://doi.org/10.17632/5ny7cth7vw.2 (CC BY 4.0).

Özgün Excel dosyası 351 kayıt ve 53 sütun içerir. Bu depoda yeniden dağıtılmamaktadır. Dosyayı veri setinin belirtilen sürümünden edinerek değiştirmeden, yalnızca yerel ve özel bir dizinde saklayınız. Varsayılan girdi yolu `data/original.xlsx` olup `--data` parametresiyle başka bir dosya yolu belirtilebilir.

Arşivlenen analizlerde kullanılan dosyanın SHA-256 değeri:

```text
0543856b32f0dddfe0f16abf695890e750d8d77ca15f1243415a582d4478fe9c
```

Analiz betiği girdi dosyasının bütünlüğünü bu değer üzerinden kontrol eder. Veri seti hassas anket yanıtları içermektedir; özgün veri toplama sürecindeki etik kurul onayı, bilgilendirilmiş onam ve anonimleştirme işlemleri doğrulanamamıştır. Kardeş sayısı alanında geçersiz değer bulunan bir kayıt, özgün değer gösterilmeden ana analizden çıkarılmıştır. Bu kayıt yalnızca kardeş sayısı ve CGPA değişkenlerinin kullanılmadığı belirli duyarlılık analizine dahil edilmiştir. Arşivlenen çıktılarda katılımcı düzeyinde ham kayıt bulunmaz. Özgün dosyayı, katılımcı düzeyindeki tanılama çıktılarını ve geçici dosyaları yerel ortamda saklayınız ve yeniden dağıtmayınız.

## 2. Kurulum

Python 3.11 veya 3.12 kullanılabilir; tam analiz ve CSV karşılaştırması Python 3.13.5 ile de doğrulanmıştır. Altı doğrudan Python bağımlılığının sürümleri [`requirements.txt`](requirements.txt) dosyasında sabitlenmiştir. Depoyu indirip ana dizininde bir terminal açınız.

**Windows (PowerShell)**

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

**macOS / Linux**

```bash
python3.11 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

Python 3.12 kullanılıyorsa sanal ortam oluşturma komutundaki sürümü buna göre değiştiriniz. Sanal ortam depoya dahil edilmemiştir.

## 3. Analizlerin yeniden üretilmesi

Aşağıdaki komutlarda özgün Excel dosyasının kendi bilgisayarınızdaki yolunu belirtiniz. Tam çalıştırma; veri ön işleme, ana keşifsel ve kısıtlanmış birliktelik kuralı analizleri, duyarlılık analizleri, 499'ar tekrarlı iki permütasyon analizi, 3.000 tekrarlı bootstrap, koşullu Fisher testleri, tamamlayıcı Mann–Whitney karşılaştırmaları ve şekil üretimini kapsar.

**Windows (PowerShell)**

```powershell
.\.venv\Scripts\python.exe run_all.py --data "C:\private\original.xlsx"
```

**macOS / Linux**

```bash
.venv/bin/python run_all.py --data "$HOME/private/original.xlsx"
```

Daha kısa bir çalıştırma için komutun sonuna `--quick` ekleyiniz. Bu seçenek iki permütasyon simülasyonunu ve bootstrap tekrarlarını atlar; gözlenen aday kural sayılarının hesaplanması ve diğer yeniden örnekleme gerektirmeyen analizler yürütülür. Makaledeki tüm analizleri yeniden üretmek için tam çalıştırma gerekir.

Çıktılar varsayılan olarak `results/primary/`, `results/supplementary/` ve `results/figures/` dizinlerinde oluşturulur. `--output` ile farklı bir çıktı dizini seçilebilir. Bu üç alt dizin her çalıştırmada yeniden oluşturulduğundan başka dosyaları burada saklamayınız. Depo ana dizinindeki arşivlenmiş çıktılar değiştirilmez.

Komut seçenekleri için sanal ortamın Python yorumlayıcısıyla `python run_all.py --help` komutunu çalıştırabilirsiniz. `scripts/` dizinindeki notebook inceleme amacıyla sunulmuştur; önerilen analiz giriş noktası `run_all.py` dosyasıdır.

## 4. Arşivlenmiş çıktılar ve doğrulama

Toplulaştırılmış CSV dosyaları, özgün Excel dosyası edinilmeden de incelenebilir. Bağımlılıkları kurduktan sonra sanal ortamın Python yorumlayıcısıyla aşağıdaki komutu çalıştırınız:

```bash
python verify_archive.py
```

Windows'ta `python` yerine `.\.venv\Scripts\python.exe`, macOS/Linux'ta `.venv/bin/python` kullanılabilir. Betik SHA-256 manifestini, kural sayılarını, destek/güven/lift hesaplarını, kural kümelerinin kesişimlerini, permütasyon özetlerini, koşullu Fisher testlerini, seçilmiş kuralların bootstrap üstverilerini, lift eşik uygunluğunu ve tamamlayıcı karşılaştırmaların düzeltmelerini denetler. Bu işlem arşivlenmiş çıktıların tutarlılığını sınar; katılımcı düzeyindeki verilerden analizleri yeniden çalıştırmaz.

Analizleri çalıştırdıktan sonra üretilen CSV dosyalarını arşivle karşılaştırmak için:

```bash
python verify_archive.py --results results
```

Karşılaştırma sayısal toleranslar kullanır ve seçilen çalıştırmada üretilmemiş arşiv CSV'lerini bildirir. İkili şekil dosyalarını karşılaştırmaz; bootstrap tekrarlarının tamamının arşivlenmesini gerektirmez. [`ARCHIVE_SHA256.txt`](ARCHIVE_SHA256.txt) dağıtılan dosyaların bütünlük değerlerini içerir.

### Beklenen sonuçlar

| Analiz | Beklenen sonuç |
|---|---:|
| Ana keşifsel analiz (49 değişken, N = 328) | 7.036 kural |
| Aynı katılımcılar (47 değişken, N = 328) | 6.973 kural |
| Alternatif tam vakalar (47 değişken, N = 342) | 7.144 kural |
| Dışlanan kayıt dahil (47 değişken, N = 343) | 7.120 kural |
| Aday karşılaştırmalar / destek koşulunu sağlayan adaylar | 360.625 / 34.265 |
| Tam bağımsızlık permütasyonu (499 tekrar) | Ortalama 0,1122 kural; en yüksek 3 |
| DASS-21 blok permütasyonu (499 tekrar), alanlar arası kurallar | Gözlenen 2.246; sıfır hipotezi altında ortalama 2.109,34; p = 0,092 |
| Dört kural kümesinin kesişimi / birleşimi | 6.762 / 7.413 (%91,22) |
| Kısıtlanmış ana analiz | 0 kural |
| Sabit temsilî kurallar / kural başına bootstrap tekrarları | 30 / 3.000 |
| Tamamlayıcı Mann–Whitney karşılaştırmaları | 12; bir düzeltilmiş p < 0,05 |

Ana eşikler: destek ≥ 0,15, güven ≥ 0,70, lift ≥ 1,40. Kurallar bir veya iki öncül öğesi ve tek sonuç öğesinden oluşur. Keşifsel ön taramada 0,10 destek alt sınırı uygulanır ve yaygınlığı %85'i aşan öğeler dışlanır. Rastgele sayı üretimi için kullanılan tohumlar: `20261120` (tam bağımsızlık permütasyonu ve bootstrap), `20261208` (blok permütasyonu).

### Depo yapısı ve makaledeki tablolarla eşleştirme

| Konum | İçerik / makaledeki karşılığı |
|---|---|
| `scripts/` | Ön işleme, kodlama, Apriori, permütasyon, bootstrap, Fisher testleri, tamamlayıcı karşılaştırmalar, kural örtüşmesi ve çizim betikleri |
| `primary/01_*`–`04_*` | Veri denetimi, kategori frekansları, Ek Tablo A1 ve iç tutarlılık |
| `primary/06_A_ana_esik_tum_kurallar.csv` | Ana analizin tam kural listesi ve istatistikleri |
| `primary/07_A_Tablo4_psikososyal.csv` | Tablo 5: temsilî psikososyal kurallar |
| `primary/08_A_Tablo5_akademik_sosyal.csv` | Tablo 6: temsilî akademik ve sosyal kurallar |
| `primary/09_A_Tablo6_aile_yasam.csv` | Tablo 7: temsilî aile ve yaşam koşulları kuralları |
| `primary/11_*`–`13_*` | Keşifsel eşik duyarlılığı, alternatif örneklem, karşılaştırma ailesi büyüklükleri (Tablo B4 dahil) |
| `primary/14_*`–`17_*`, `21_*`, `22_*` | Kısıtlanmış kurallar, eşik duyarlılığı (Tablo 8), karşılaştırma aileleri, alternatif puan kategorileri ve öncüller |
| `primary/19_*`, `20_*` | Temsilî kural seçimi ölçütleri ve toplulaştırılmış kodlama denetimi |
| `supplementary/Tablo_3_Kural_Olanaklari.csv` | Tablo 3: aday, destek koşulunu karşılayan ve tüm eşikleri karşılayan kural sayıları ve oranları |
| `supplementary/Tablo_9_Lift_Esik_Uygunlugu.csv` | Tablo 9: puan kategorisi yaygınlıkları, lift tavanları ve eşik uygunluğu |
| `supplementary/Tablo_B2_30_Kural_Bootstrap.csv` | Tablo B2: sabit kurallara ilişkin bootstrap aralıkları |
| `supplementary/Tablo_B3_DASS21_12_Karsilastirma.csv` | Tablo B3: kategorilere ayrılmamış puanların tamamlayıcı karşılaştırmaları |
| `supplementary/*Permutasyon*.csv` | Tablo B5: iki karşılaştırma dağılımı, tekrar sayıları ve özetleri |
| `supplementary/Tablo_B6_Fisher_Bilesenleri.csv` | Tablo B6: ayrı koşullu Fisher testleri ve güven farkları |
| `supplementary/Kurallar_[A–D]_*.csv` | Dört analiz koşulunda eşikleri karşılayan yönlü kuralların tam listeleri |
| `supplementary/Kural_Kumesi_Ortusme_Ozeti.csv`, `Tum_Analizler_Ortusme.csv` | Tablo B7: ikili ve dört yönlü kural kümesi örtüşmesi |
| `supplementary/Degisken_Bazinda_Eksik_Veri_N350.csv` | Değişken bazında toplulaştırılmış eksik veri özeti |
| `figures/` | Şekil 1 (PNG ve SVG) |

`primary/11_A_duyarlilik_esikleri.csv` dosyasında `psikososyal_sonuclu` ibaresini içeren alanlar arası sütunlar yalnızca sonuç öğesi psikososyal olan kuralları ifade eder (ana eşiklerde 2.238). Tablo 3'teki alanlar arası sınıf ise her iki yönü kapsayan 2.246 kuralı içerir.

Önceki Tablo 4–6 dosya adları uyumluluk amacıyla korunmuştur; güncel makaledeki karşılıkları Tablo 5–7'dir. Tablo B5'te blok permütasyonunda değişmeyen üç kural grubu çizgi ile gösterilir; arşiv CSV'sinde bu gruplar için formülden hesaplanan Monte Carlo p değeri 1,0 olarak yer alır.

## 5. Yorum ve sınırlılıklar

Birliktelik kuralları kaydedilmiş anket yanıtlarını betimler; nedensellik, bağımsız psikolojik yapılar veya klinik tanı ortaya koymaz. Puan kategorileri işlemsel sayısal aralıklardır; özgün DASS-21 uygulama koşulları yeterince belgelenmemiştir. Aday kural sayıları ve temsilî kurallar gözlenen verilere bağlıdır. Bonferroni düzeltmesi seçim sonrası aile düzeyinde Tip I hata kontrolünün sağlandığını göstermez; sabit kurallara ilişkin bootstrap aralıkları kural seçimi belirsizliğini içermez. Permütasyon analizleri farklı sıfır hipotezi koşullarını değerlendirir; hiçbiri bağımsız örneklemde doğrulama sağlamaz. Tamamlayıcı Mann–Whitney karşılaştırmaları farklı bir analitik soruya yanıt verir ve kategorileştirmenin etkisini tek başına ayrıştırmaz.

## 6. Atıf ve sürüm bilgisi

Erdurak, Y. (2026). *University students’ psychosocial, academic, and social indicators: Apriori analysis scripts*. GitHub. https://github.com/ysnerd/university-students-apriori-analysis

Analizlerin yeniden üretilebilirliğini sağlamak amacıyla, atıflarda yalnızca kod deposunun varsayılan dalına (default branch) değil, analizlerde kullanılan dosyalara karşılık gelen belirli bir sürüme (release) veya tam commit kimliğine yer verilmelidir. Özgün veri setine ayrıca yukarıda belirtilen sürüme özgü DOI üzerinden atıf yapılmalıdır. Veri setinin CC BY 4.0 lisansı yalnızca veri setine ilişkindir. Bu kod deposu için ayrı bir yazılım lisansı belirtilmemiştir.
