# Nur Yolu

Çocuklar için sesli, üç boyutlu eğitici macera oyunu. Peygamberlerin hayatı, İslam'ın doğuşu, güzel ahlak ve Türk-İslam tarihi; Türkçe, İngilizce ve Rusça.

- 12 oynanabilir bölüm, 56 sesli canlandırma filmi, dersler, kelime sözlüğü ve soru oyunları
- Tarayıcıda çalışır, kurulum gerekmez

## Bilgisayarda açmak

```
python3 -m http.server 8123
```

Sonra tarayıcıda `http://localhost:8123/game/` adresini aç. Dosyaya çift tıklamak yetmez, küçük bir sunucu gerekir.

## İnternette açmak

Oyunun adresi: https://muhammedlky.github.io/nur-yolu/

`main` dalına her gönderimde kendiliğinden güncellenir (**Settings > Pages > Source: GitHub Actions** seçili olmalı).

## Klasörler

| Klasör | İçinde ne var |
|---|---|
| `game/` | Oyunun kendisi |
| `conv/` | Seslendirme, müzik, görsel ve test araçları |

Kullanılan kaynaklar için [KAYNAKLAR.md](KAYNAKLAR.md), geliştirme notları için [CLAUDE.md](CLAUDE.md).
