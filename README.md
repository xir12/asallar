<div align="center">

# 🔢 Asal Sayılar

**Asal sayıları durmadan bulan iki Python programı**

![Python](https://img.shields.io/badge/Python-3-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Yapan](https://img.shields.io/badge/yapan-Xir-8A2BE2?style=for-the-badge)

</div>

---

## ✨ Özellikler

- ➗ **Asallarla bölme:** Sayılar yalnızca bulunan asallara bölünür.
- ⚡ **Hızlandırılmış sürüm:** Yalnızca kareköke kadar olan asallarla bölme yapar.
- ♾️ **Sürekli arama:** Sen durdurana kadar asal sayı bulur.
- 📝 **Büyüyen liste:** Her yeni asal listeye eklenir ve yazdırılır.

## 📁 Dosyalar

| Dosya | Yöntem | Gereksinim |
|---|---|---|
| `asalsayilar.py` | Bulunan tüm asallara böler | Python 3 |
| `asalsayilar-hizlandirilmis.py` | Kareköke kadar olan asallara böler | Python 3, `karekok` |

## 📦 Gereksinimler

Yalnızca hızlandırılmış sürüm için:

```bash
pip install karekok
```

## 🚀 Kullanım

Normal sürüm:

```bash
python asalsayilar.py
```

Hızlandırılmış sürüm:

```bash
python asalsayilar-hizlandirilmis.py
```

Durdurmak için `CTRL+C`.

### Çıktı

```
[2, 3, 5, 7]
11
13
17
19
...
```

## ⚙️ Nasıl çalışır?

| Adım | Normal | Hızlandırılmış |
|:---:|---|---|
| 1️⃣ | Liste `2, 3, 5, 7` ile başlar | Aynı |
| 2️⃣ | `8`’den itibaren sayılar denenir | Sayının karekökü de hesaplanır |
| 3️⃣ | Tüm asallarla bölme denenir | Kareköke eşit ya da küçük asallarla bölme denenir |
| 4️⃣ | Hiçbirine tam bölünmeyen sayı listeye eklenir ve yazdırılır | Aynı |

## √ Karekök Kuralı

> Her bileşik sayının, kareköküne eşit ya da ondan küçük en az bir asal böleni vardır.

**Neden?** `n = a × b` olsun. `a` ve `b`'nin ikisi de `√n`'den büyük olsaydı çarpımları `n`'den büyük olurdu. Demek ki en az biri `√n`'e eşit ya da ondan küçüktür.

**Örnek:** `√91 ≈ 9,54` olduğundan `2, 3, 5, 7` ile denemek yeter. `91 = 7 × 13` olduğu için asal değildir.

Hızlandırılmış sürüm bu kuralı kullanır: karekökten büyük asalları denemez.

## 🤝 Katkı

Hata bulursan ya da bir fikrin varsa **Issue** aç veya **Pull Request** gönder.

---

<div align="center">

⭐ Beğendiysen yıldız bırakmayı unutma!

**Xir** tarafından yazıldı

</div>
