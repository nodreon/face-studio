# Face Studio V5

Ses dosyasından konuşan 2D avatar videosu yapan, bilgisayarınızda çalışan ücretsiz bir program (Windows).

**English:** A free Windows app that runs on your own computer and turns an audio file into a talking 2D avatar video. [Read more in English](#english-short)

![Face Studio ile hazırlanmış konuşan avatar](resimler/konusan-avatar.gif)

**[⬇ Face Studio V5'i indirin (ZIP)](https://github.com/nodreon/face-studio/releases/latest/download/Face-Studio-V5.zip)**

![Face Studio V5 programı: solda adımlar, ortada konuşan yüz, sağda duygu ayarları](resimler/program.png)

- Ağız, sesle senkronize oynar (Rhubarb Lip Sync).
- 25 duygu ve ifade: elle, zaman çizelgesiyle ya da isteğe bağlı otomatik duygu analiziyle.
- Doğal hareket: baş boyundan sağa sola döner, saç oynar, nefes ve omuz hareketi.
- **V5'te yeni:** aynı sahnede 4 avatara kadar karşılıklı konuşma (diyalog), konuşmayan avatarın konuşana bakması, kayıtlı ayarlar ve otomatik kayıt, ön plan resmi.
- Video çıktısı: 720p / 1080p / 4K, 16:9 · 9:16 · 1:1, MP4 ya da şeffaf WebM.
- Her şey kendi bilgisayarınızda çalışır; ses ve avatarlarınız internete gönderilmez.

## Gerekenler

- Windows 10 veya 11 (64 bit)
- İlk kurulum için internet bağlantısı (Python paketleri, FFmpeg, Rhubarb ve yapay zekâ modelleri indirilir; birkaç GB yer kaplar)
- Avatar hazırlamak için ChatGPT (resim üretebilen bir hesap)

## Kurulum

1. [**Face-Studio-V5.zip**](https://github.com/nodreon/face-studio/releases/latest/download/Face-Studio-V5.zip) dosyasını indirin ve ZIP'i yeni bir klasöre çıkarın.
2. Klasördeki **`start.bat`** dosyasına çift tıklayın.
   - İlk açılışta kurulum kendiliğinden başlar. Python yoksa `winget` ile Python 3.11 kurulur; FFmpeg ve Rhubarb indirilir.
   - Kurulum bitince program tarayıcıda açılır: `http://127.0.0.1:8765`
3. Sonraki açılışlarda yine `start.bat` yeterlidir.

Windows "Bilinmeyen yayımcı" uyarısı verirse **Ek bilgi → Yine de çalıştır** deyin.

## Genel akış

Soldaki menüyü sırayla izleyin: **1 Avatar → 2 Ses ve konuşma → 3 Duygu → 4 Doğal hareket → 5 Video çıktısı**.

---

## 1. Avatar

### Avatarı ChatGPT'de hazırlama

1. **Promptu kopyala**'ya basın (prompt `promptlar/prompt_v46.txt` dosyasıdır), **ChatGPT'yi aç** ile ChatGPT'ye geçin.
2. Kendi fotoğrafınızı yükleyip promptu yapıştırın. Tarz, kadraj ve kıyafet seçeneklerinden seçiminizi yazın (ör. `2, B, 4`).
3. ChatGPT avatarı ve parça sayfalarını gösterir. Beğenirseniz **devam** yazın.
4. Verdiği ZIP dosyasını indirin ve **Kafa ZIP'i (yüz paketi)** alanından açın.

### Ayrı kafa ve gövde (isteğe bağlı)

Konuşurken el kol hareketi yapan bir gövde için iki ayrı ZIP üretilir:

- **Kafa:** **V11 kafa promptunu kopyala** (`promptlar/prompt_v11_kafa.txt`).
- **Gövde:** **V11 gövde promptunu kopyala** (`promptlar/prompt_v11_govde.txt`).

Önce kafa ZIP'ini, sonra **Gövde ZIP'i** alanından gövde ZIP'ini yükleyin. Kafa gövdeye kendiliğinden takılır. **Gövde tenini kafaya uydur** seçiliyse gövdenin boyun ve el rengi yüzün tenine boyanır. **Kafa boyutu / Kafa yatay konum / Kafa dikey konum** kaydırıcılarıyla elle ayarlayabilir, **Kafa ayarını sıfırla** ile geri alabilirsiniz.

Program iki tür kafa ZIP'ini de açar: saç katmanlı yeni tip (83 parça) ve eski tip (81 parça). Eski tipte saçın oynaması için **Doğal hareket → Saç seçimi → Renkle seç** ile saça tıklayın.

### Son açılan avatarlar ve gövdeler

Açtığınız kafalar **Son açılan avatarlar**, gövdeler **Son açılan gövdeler** listesinde saklanır; bir dahaki sefere tek tıkla açılır. **Listeyi tut** kapalıysa liste tutulmaz.

### Sahneye avatar ekleme (diyalog, en fazla 4 avatar)

Tek avatarla çalışacaksanız bu bölüme dokunmayın.

1. **+ Avatar ekle**'ye basın. Her basış sahneye bir avatar daha ekler; her biri için bir kart açılır.
2. Her kartta o avatarın kafa ZIP'ini ve (isteğe bağlı) gövde ZIP'ini yükleyin. Kartta kafa boyutu ve konumu ayrı ayrı ayarlanır. **Kaldır** avatarı sahneden çıkarır.
3. Kitaplıktan açmak için **"Aşağıdaki listelerden seçilen kafa ve gövde hangi avatara yüklensin?"** kutusundan avatarı seçin, sonra listeden kafayı ya da gövdeyi tıklayın.
4. Her avatarın sesi **Ses ve konuşma**, duygusu **Duygu** sekmesinde kendi kartındadır (Avatar 1 · ses, Avatar 2 · ses ...).

### Sahne: kim ne zaman konuşur

**Konuşma sırası** kutusunda dört yol vardır:

| Seçenek | Ne zaman kullanılır |
|---|---|
| **Hepsi aynı anda, baştan** | Her avatar için ayrı, aynı uzunlukta ve önceden hizalanmış ses kaydınız varsa (bir avatar konuşurken öbürünün kaydında sessizlik vardır). En kolayı budur. |
| **Saniye ile** | Her avatarın başlama saniyesini yazarsınız. O anda başka avatar cümlesinin ortasındaysa cümle bitince başlar. |
| **Metin ile** | Her satıra avatar numarası ve cümleyi yazarsınız (`1: Merhaba.` alt satıra `2: Merhaba, nasılsın?`). Sesler cümlelere bölünür ve metindeki sırayla konuşturulur. |
| **Boşluklu ses kayıtları** | Her kayıtta öbürünün konuştuğu yerler sessizdir; bir avatarın boşluğu öbürünün sözü bitene kadar uzatılır. **Boşluk sayılacak en kısa sessizlik** ayarlanabilir. |

**Sahneyi oynat** ile sahneyi deneyin. **Ses ve konuşma** sekmesindeki **Senkronize et ve oynat** ve alttaki oynatıcının oynat/duraklat düğmesi de birden fazla avatar varken bütün sahneyi birlikte oynatır, duraklatır ve ileri geri sarar.

### Bakış ve dinleme

- Konuşmayan (dinleyen) avatar zamanın **%85**'inde konuşana, **%10**'unda seyirciye (kameraya), **%5**'inde öbür yana bakar.
- Konuşan avatar zamanın **%30**'unda dinleyene, **%65**'inde seyirciye, **%5**'inde öbür yana bakar.
- Bakılan yöne kafa da hafifçe (yaklaşık 2 derece) eğilir. Duygu gözü (ör. mutlu, şaşkın) korunur, gözbebeği o gözün içinde kayar.
- Dinleyen avatar el hareketi yapmaz ve ağzını oynatmaz. Bütün avatarlar kendiliğinden göz kırpar.
- Kimin konuştuğu ses dosyasının çalmasından değil, sesteki gerçek konuşma aralıklarından bulunur.

### Kayıtlı ayarlar

Sayfanın en üstündeki **Kayıtlı ayarlar** kartı bütün avatarları (kafa, gövde, boyut, konum), sesleri, duygu çizelgelerini, sahne sırasını ve video ayarlarını saklar.

- **Kaydet:** Bir **Kayıt adı** yazıp basın. Aynı isim varsa üzerine yazmadan önce sorar.
- **Aç:** **Kayıtlar** listesinden seçip basın; sayfa yenilenmiş olsa da her şey geri gelir.
- **Sil:** Seçili kaydı (onay sorarak) siler.
- **Son ayarları otomatik kaydet, sayfa açılınca geri yükle:** Açıksa (varsayılan) her değişiklikten birkaç saniye sonra ayarlar "Son ayarlar (otomatik)" adıyla saklanır ve sayfa açılınca kendiliğinden yüklenir.

Kayıtlar tarayıcınızda saklanır. Tarayıcının site verilerini temizlerseniz kayıtlar da silinir. Kafa ve gövdeler "Son açılan" listelerinden alınır; listeden silinmiş bir kafa açılışta "Bulunamayan" diye bildirilir.

---

## 2. Ses ve konuşma

1. **Ses dosyası** alanından sesinizi seçin (MP3, WAV, OGG vb.).
2. **Senkronize et ve oynat**'a basın. Ses analiz edilir, ağız sese göre oynar.
   - Analiz sonucu saklanır: aynı ses dosyası bir daha analiz edilmez, sonraki oynatmalar beklemeden başlar.
3. **Duraklat** ve **Konuşmayı durdur** ile oynatmayı yönetin.
4. **Ağız zamanlama düzeltmesi (ms):** Ağız sesten önde ya da geride kalıyorsa kaydırın.
5. **Konuşma yoğunluğu:** Ağız hareketinin büyüklüğü.
6. **10 konuşma ağız şekli (elle deneme):** Ağız şekillerini tek tek görmek için.

Konuşma bittiğinde ağız kapanır. Ağzı açık bir duygu (şaşkın, korkmuş, gülen, ağlayan, heyecanlı, dehşete düşmüş) seçiliyse konuşma bittikten 1,2 saniye sonra ağız kapanır, gözler ve kaşlar duyguda kalır.

## 3. Duygu

Her avatarın kendi duygu kartı vardır (Avatar 1 · duygu, Avatar 2 · duygu ...). Üç yol:

- **Elle:** **25 duygu ve ifade** düğmelerinden birine basın. **Duygu yoğunluğu** ifadenin gücünü ayarlar.
- **Otomatik duygu (isteğe bağlı):** İşaretleyin; duygu konuşmadan kendiliğinden çıkarılır.
- **Duygu zaman çizelgesi:** Her satıra zaman ve duygu yazın (`0:03.5 Mutlu`, `12 şaşkın`), **Çizelgeyi uygula**'ya basın.
  - Hazır örnek için **Örneği yükle** ya da depodaki [`duygu_ornek.txt`](duygu_ornek.txt).
  - **Ses çalarken tıkladığım duyguyu o saniyeye yaz** açıkken sesi oynatıp doğru anlarda duygu düğmelerine basın; çizelge kendiliğinden yazılır.
  - **TXT olarak kaydet** ile saklayın, **Ya da .txt dosyasından yükleyin** ile geri açın.
  - Yazılabilecek duygu adları **Yazılabilecek 25 duygu adı** bölümündedir.

## 4. Doğal hareket

- **Kafa hareketi → Ne zaman hareket etsin:** *Kendiliğinden*, *Karışık* ya da *Yalnız vurgularda*. **Hareket hızı**, **Bekleme süresi** ve **Vurgu hassasiyeti** ayarlanır.
- **Saç seçimi:** Saç katmanı olmayan avatarlarda oynayacak saç alanını seçer (**Katmandan seç** ya da **Renkle seç**, **+ Ekle / − Çıkar**, **Bitti**).

## 5. Video çıktısı

1. **Arka plan:** Düz renk, Şeffaf, Resim ya da Video. Resim seçilmezse renk çubukları kullanılır. Video arka plan sessiz ve döngüde oynar.
2. **Ön plan resmi (isteğe bağlı):** Şeffaf PNG; avatarların önünde durur (ör. ayakları kapatan masa). **Ön planı kaldır** ile çıkarılır.
3. **Çözünürlük** (720 / 1080 / 2160) ve **Kadraj** (16:9 / 9:16 / 1:1).
4. **Ayarlanan avatar:** *Hepsi birlikte* seçiliyse **Avatar boyutu / Yatay konum / Dikey konum** bütün avatarları birlikte taşır; bir avatar seçilirse yalnız onu.
5. **Video oluştur:** Bütün sahneyi (birden fazla avatar varsa bütün seslerin karışımıyla) kare kare işleyip MP4 ya da şeffaf WebM verir. **İptal** ile durdurulur.

### Hızlı ekran kaydı

İşleme beklemeden sahneyi gerçek zamanlı kaydeder. Şeffaf seçiliyse şeffaf WebM, değilse MP4 verir. **Kayıt başlayınca sesi baştan çal, ses bitince kaydı durdur** açıksa kayıt sesle birlikte başlar ve biter. Kayıt sırasında sekme önde kalmalıdır.

---

## Örnek: iki avatarlı diyalog

1. **Avatar** sekmesinde Avatar 1'in kafasını (ve gövdesini) yükleyin.
2. **+ Avatar ekle** ile Avatar 2'yi ekleyip kafasını yükleyin.
3. **Konuşma sırası:** *Hepsi aynı anda, baştan* (her avatar için hizalanmış, aynı uzunlukta ses kaydınız varsa).
4. **Ses ve konuşma** sekmesinde Avatar 1 ve Avatar 2'nin seslerini seçin, **Senkronize et ve oynat**'a basın.
5. **Duygu** sekmesinde her avatara çizelge yazın ya da TXT yükleyin.
6. **Video çıktısı** sekmesinde arka planı, ön planı ve konumları ayarlayıp **Video oluştur**'a basın.
7. Sahneyi tekrar kullanmak için **Kayıtlı ayarlar → Kaydet**.

## Sorun giderme

- **Kurulum yarıda kaldı:** `setup.bat` dosyasını çalıştırarak kurulumu yeniden başlatın.
- **Program açılmıyor / 8765 portu kullanımda:** Açık kalan eski Face Studio penceresini kapatıp `start.bat`'ı yeniden çalıştırın.
- **Değişiklik görünmüyor:** Tarayıcıda sayfayı yenileyin (F5). Son ayarlar kendiliğinden geri yüklenir.
- **İkinci avatar konuşmuyor:** Her avatarın ses dosyasının **Ses ve konuşma** sekmesinde kendi kartında seçili olduğunu kontrol edin, sonra **Senkronize et ve oynat**'a basın.
- **Otomatik duygu çalışmıyor:** İsteğe bağlıdır; dudak senkronu ve elle duygu seçimi onsuz da çalışır.

## Kullanılan açık kaynak araçlar

Kurulum sırasında indirilir, bu depoya dahil değildir:
[Rhubarb Lip Sync](https://github.com/DanielSWolf/rhubarb-lip-sync) · [FFmpeg](https://ffmpeg.org) · [faster-whisper](https://github.com/SYSTRAN/faster-whisper) (Silero VAD dahil) · [Transformers](https://github.com/huggingface/transformers) · [PyTorch](https://pytorch.org)

---

## English (short)

Face Studio V5 is a free, local Windows app that turns audio into a talking 2D avatar video (lip sync, 25 emotions, natural head/hair motion, MP4 or transparent WebM export). New in V5: up to 4 avatars in one scene talking to each other, listeners looking at the speaker, named and automatic saved settings, and a foreground image. [Download the ZIP](https://github.com/nodreon/face-studio/releases/latest/download/Face-Studio-V5.zip), extract it, and run `start.bat`; the first run installs everything it needs. Avatars are made with ChatGPT using the prompts in `promptlar/` (the prompts and UI are in Turkish).

## Lisans

MIT — ayrıntı için `LICENSE` dosyasına bakın.
