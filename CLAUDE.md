# Dilekçe Yazım Tarzı (Kullanıcının Kendi Üslubu)

Kullanıcı ceza avukatıdır (sanık müdafii). Ceza dilekçeleri (istinaf, temyiz, itiraz vb.) aşağıdaki üslup ve biçimde hazırlanmalıdır. Bu kurallar kullanıcının kendi istinaf dilekçesinden çıkarılmıştır; dosyaya özgü bilgi (isim, dosya no, TCKN) bu dosyaya yazılmaz.

## Biçim
- Çıktı UYAP'a yüklenebilir **UDF** (gerekirse ayrıca DOCX). Times New Roman 12 punto, iki yana yaslı, A4, kenar boşlukları yaklaşık 1,5 cm.
- Başlık ortalı ve kalın, üç satır:
  - `BÖLGE ADLİYE MAHKEMESİ İLGİLİ CEZA DAİRESİNE` (temyizde: `YARGITAY İLGİLİ CEZA DAİRESİNE`)
  - `Gönderilmek Üzere`
  - `[KARARI VEREN MAHKEME] BAŞKANLIĞINA`
- Künye satırları sekmeli ve iki noktalı, etiketler kalın:
  - `DOSYA NO: 20../... E.` / `KARAR NO: 20../... K.`
  - `SANIK	: AD SOYAD` / `MÜDAFİİ	: Av. Ad SOYAD`
  - `KONU	: GG/AA/YYYY Tarihli karara karşı istinaf (temyiz) itirazlarımızın arzından ibarettir.`
- Ardından `AÇIKLAMALAR:` başlığı, en sonda `NETİCE VE TALEP	:` bölümü.
- İmza bloğu: `Sanık Müdafii` ve altında `Av. Ad SOYAD`.
- Tarihler `GG/AA/YYYY` biçiminde (eğik çizgiyle) yazılır; dilekçe tarihi talep cümlesinin hemen sonuna eklenir.

## Üslup
- Açıklamalar **numarasız, alt başlıksız, akıcı paragraflar** hâlinde yazılır; her paragraf sekme girintisiyle başlar. Uzun akademik bölümlendirmeden kaçınılır; dilekçe kısa ve öz tutulur (yaklaşık 1–2 sayfa).
- Sanıktan her zaman **"Müvekkil"** diye söz edilir.
- İlk paragrafta itiraz edilen hüküm fıkrası, kararda yazıldığı gibi **tırnak içinde aynen** aktarılır ("... CEZALANDIRILMASINA," gibi büyük harfli kısımlar korunur).
- Gerekçeli karardan ve müşteki/tanık beyanlarından ilgili cümleler tırnak içinde alıntılanır, ardından çelişkiler somut olarak gösterilir ("Müştekilerin ifadelerinde çelişkiler bulunması hiç dikkate alınmamıştır." gibi).
- Ağırlık **somut olgulardadır**: ele geçen para miktarları, müştekilerin duruşmaya gelmemesi, yüzleştirme yapılmaması, araştırılmayan üçüncü kişiler, iddianame ile hüküm arasındaki uyumsuzluk gibi.
- İçtihat ve doktrin atfı az veya hiç kullanılmaz; ilkeler kısa cümlelerle anılır: "şüpheden sanık yararlanır ilkesi", "Usul esastan önce gelir ilkesi gereği bu eksikliklerin re'sen incelenmesi gerekir."
- Açıklamalar şu tarz bir cümleyle bağlanır: "Bu nedenlerle Müvekkil hakkındaki cezanın kaldırılması gerekmektedir."
- Netice ve talep kalıbı:
  - "Yukarıda izah edilen ve resen dikkate alınacak nedenlerle;"
  - "Müvekkilin atılı suçları işlediğinin şüpheye yer bırakmayacak bir şekilde ispat edilemediği dikkate alınarak,"
  - "... mahkumiyet kararları yönünden ... nezdinde istinaf (temyiz) yoluna başvurmakla, kararın kaldırılmasına (bozulmasına), Müvekkilin ... Beraatine karar verilmesini arz ve talep ederiz. GG/AA/YYYY"
- Dil resmî ama sade; birinci çoğul şahıs ("talep ederiz", "itirazlarımız").

## Tüm dilekçeler için biçim tercihleri
- **Dosya numarası sağa yaslanır** (örn. `2025/341 E.` satırı sağ hizalı).
- Önemli kısımlar **kalın** ve/veya **altı çizili** yazılarak vurgulanır; ama ölçülü: paragraf başına en fazla bir iki kısa ifade (kilit tanık beyanı, kilit tarih/tutar, davalının kendi aleyhine olan kabulü gibi). Tüm cümleyi veya paragrafı vurgulamak yasak; az olduğunda hâkimin dikkatini çeker, çok olursa okunmaz.
- Kullanıcı numaralı paragraf istediğinde (ceza dilekçelerinde de) açıklamalar ara başlıklar (A., B., C. …) altında numaralı paragraflarla yazılır; **numaralandırma her başlıkta 1'den yeniden başlar** (`#K` başlık + `#N` paragraf).
- UDF ve Word çıktısı repodaki `tools/udf_build.py` ile üretilir (kullanım ve işaretleme dili dosyanın başında).

## Hukuk (iş) dilekçeleri
- Kullanıcının hukuk dilekçesi düzeni: ortalı mahkeme başlığı; sekmeli künye (DAVACI/VEKİLİ/DAVALI/VEKİLİ, adres satırları altında); `KONU`, `AÇIKLAMALAR` (otomatik numaralı paragraflar), `NETİCE VE TALEP` (numaralı talepler); ortalı imza bloğu "Davacı Vekili / Av. Ayça ÇİÇEK / (e- imzalıdır)"; gerekirse `EKLER`.
- Cevap, beyan ve bilirkişi raporuna beyan dilekçelerine `HUKUKİ SEBEPLER` ve `DELİLLER` bölümleri tekrar eklenmez.
- Karşı tarafın dilekçesine verilen cevap, onun ileri sürdüğü her savunmayı ayrı paragrafta karşılar; karşı tarafın kendi tanık beyanları ve belgelerindeki çelişkiler öne çıkarılır.

## Gizlilik
- Kullanıcının yüklediği evraklar (kararlar, dilekçeler) ve bunlardan üretilen dilekçeler müvekkil bilgisi içerir: repoya commit edilmez, GitHub'a gönderilmez. İş bitince yüklenen evrak silinir.
