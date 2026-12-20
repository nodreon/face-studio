# Face Studio

Ses dosyasından konuşan 2D avatar videosu yapan, bilgisayarınızda çalışan ücretsiz bir program (Windows).

- Ağız, sesle senkronize oynar (Rhubarb Lip Sync).
- 25 duygu ve ifade: elle, zaman çizelgesiyle ya da isteğe bağlı otomatik duygu analiziyle.
- Doğal hareket: baş boyundan sağa sola döner (kendiliğinden ya da ses vurgularında), saç oynar, nefes ve omuz hareketi.
- Video çıktısı: 720p / 1080p / 4K, 16:9 · 9:16 · 1:1, MP4 ya da şeffaf WebM.
- Her şey kendi bilgisayarınızda çalışır; ses ve avatarlarınız internete gönderilmez.

## Gerekenler

- Windows 10 veya 11 (64 bit)
- İlk kurulum için internet bağlantısı (Python paketleri, FFmpeg, Rhubarb ve yapay zekâ modelleri indirilir; birkaç GB yer kaplar)
- Avatar hazırlamak için ChatGPT (resim üretebilen bir hesap)

## Kurulum

1. Sağ üstteki **Code → Download ZIP** ile indirin ve ZIP'i yeni bir klasöre çıkarın.
2. Klasördeki **`start.bat`** dosyasına çift tıklayın.
   - İlk açılışta kurulum kendiliğinden başlar. Python yoksa `winget` ile Python 3.11 kurulur; FFmpeg ve Rhubarb indirilir.
   - Kurulum bitince program tarayıcıda açılır: `http://127.0.0.1:8765`
3. Sonraki açılışlarda yine `start.bat` yeterlidir.

Windows "Bilinmeyen yayımcı" uyarısı verirse **Ek bilgi → Yine de çalıştır** deyin.

## Avatar hazırlama (ChatGPT)

1. Programda **Avatar → Promptu kopyala**'ya basın (prompt `promptlar/prompt_v46.txt` dosyasıdır).
2. ChatGPT'ye kendi fotoğrafınızı yükleyip promptu yapıştırın. Tarz, kadraj ve kıyafet seçeneklerinden seçiminizi yazın (ör. `2, B, 4`).
3. ChatGPT avatarı ve parça sayfalarını gösterir. Beğenirseniz **devam** yazın.
4. Verdiği `avatar.zip` dosyasını indirip programda **Avatar ZIP'ini yükleyin** adımından açın.

### Ayrı kafa ve gövde (V11, isteğe bağlı)

Konuşurken el kol hareketi yapan bir gövde için iki ayrı ZIP üretilir:
- **Kafa:** **V11 kafa promptunu kopyala** (`promptlar/prompt_v11_kafa.txt`). Boyunsuz kafa; `head_interface.json` içinde bağlantı noktası, boyun ve yüz ten rengi bulunur.
- **Gövde:** **V11 gövde promptunu kopyala** (`promptlar/prompt_v11_govde.txt`). 6 kareli el hareketi klipleri ve `body_manifest.json`.

Avatar adımında önce kafa ZIP'ini, sonra gövde ZIP'ini yükleyin. Kafa gövdeye kendiliğinden takılır (yaka çenenin altına gelecek şekilde), gövdenin boyun teni kafanın boyun rengine, elleri yüz rengine boyanır. **Kafa boyutu / yatay / dikey konum** kaydırıcılarıyla elle de ayarlanabilir.

Program iki tür avatar ZIP'ini de açar: saç katmanlı yeni tip (83 parça) ve eski tip (81 parça). Eski tipte saçın oynaması için **Doğal hareket → Saç seçimi → Renkle seç** ile saça tıklayın.

## Kullanım

Soldaki menüyü sırayla izleyin: **Avatar → Ses ve konuşma → Duygu → Doğal hareket → Video çıktısı**.

- **Ses ve konuşma:** Ses dosyasını seçip **Senkronize et ve oynat**'a basın.
- **Duygu:** Üç yol var:
  - *Otomatik duygu* kutusunu işaretleyin; konuşmadan duygu kendiliğinden çıkarılır.
  - *Zaman çizelgesi* kutusuna her satıra zaman ve duygu yazın (`0:03.5 Mutlu`, `12 şaşkın`), **Çizelgeyi uygula**'ya basın. Hazır örnek için **Örneği yükle** ya da depodaki [`duygu_ornek.txt`](duygu_ornek.txt).
  - *Ses çalarken tıkladığım duyguyu o saniyeye yaz* seçeneğini açın, sesi oynatın ve doğru anlarda duygu düğmelerine basın; çizelge kendiliğinden yazılır. **TXT olarak kaydet** ile saklayın.
- **Doğal hareket:** Baş hareketi için *Kendiliğinden / Karışık / Yalnız vurgularda*, hız ve bekleme süresi ayarlanır.
- **Video çıktısı:** Çözünürlük, kadraj ve arka planı (renk çubukları, düz renk, şeffaf, resim ya da video) seçip **Video oluştur**'a basın.
- **Hızlı ekran kaydı:** İşleme beklemeden sahneyi gerçek zamanlı kaydeder (şeffaf seçiliyse şeffaf WebM, değilse MP4). Kayıt sırasında sekme önde kalmalıdır.

## Sorun giderme

- **Kurulum yarıda kaldı:** `setup.bat` dosyasını çalıştırarak kurulumu yeniden başlatın.
- **Program açılmıyor / 8765 portu kullanımda:** Açık kalan eski Face Studio penceresini kapatıp `start.bat`'ı yeniden çalıştırın.
- **Otomatik duygu çalışmıyor:** İsteğe bağlıdır; dudak senkronu ve elle duygu seçimi onsuz da çalışır.

## Kullanılan açık kaynak araçlar

Kurulum sırasında indirilir, bu depoya dahil değildir:
[Rhubarb Lip Sync](https://github.com/DanielSWolf/rhubarb-lip-sync) · [FFmpeg](https://ffmpeg.org) · [faster-whisper](https://github.com/SYSTRAN/faster-whisper) (Silero VAD dahil) · [Transformers](https://github.com/huggingface/transformers) · [PyTorch](https://pytorch.org)

---

## English (short)

Face Studio is a free, local Windows app that turns an audio file into a talking 2D avatar video (lip sync, 25 emotions, natural head/hair motion, MP4 or transparent WebM export). Download the ZIP, extract it, and run `start.bat`; the first run installs everything it needs. Avatars are made with ChatGPT using the prompt in `promptlar/prompt_v46.txt` (the prompt and UI are in Turkish).

## Lisans

MIT — ayrıntı için `LICENSE` dosyasına bakın.
