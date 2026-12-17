# مكتبة soundcloud_lib للغة APL

مكتبة soundcloud_lib للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `sclib`.

## التثبيت

```
عمار مكتبة تحميل soundcloud_lib
```

أو من داخل مشروعك:

```apl
استورد sclib
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `sclib`، فلازم تكون متسطبة:

```
pip install soundcloud-lib
```

## الكلمات اللي بتضيفها

**47 عنصراً عربياً** (الدوال: 37، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سكليب_اسينسيو_بليليست` | `sclib.asyncio.Playlist` | دالة |
| `سكليب_اسينسيو_بليليست_إلى_قاموس` | `sclib.asyncio.Playlist.to_dict` | دالة |
| `سكليب_اسينسيو_بليليست_كلين_اتريبوتيس` | `sclib.asyncio.Playlist.clean_attributes` | دالة |
| `سكليب_اسينسيو_تراك` | `sclib.asyncio.Track` | دالة |
| `سكليب_اسينسيو_تراك_إلى_قاموس` | `sclib.asyncio.Track.to_dict` | دالة |
| `سكليب_اسينسيو_تراك_اكتب_مب_3_إلى` | `sclib.asyncio.Track.write_mp3_to` | دالة |
| `سكليب_اسينسيو_تراك_جلب_تدفق_ورل` | `sclib.asyncio.Track.get_stream_url` | دالة |
| `سكليب_اسينسيو_جلب_ريساورك` | `sclib.asyncio.get_resource` | دالة |
| `سكليب_اسينسيو_جلب_وبج_فروم` | `sclib.asyncio.get_obj_from` | دالة |
| `سكليب_اسينسيو_ساوندكلاود_API` | `sclib.asyncio.SoundcloudAPI` | دالة |
| `سكليب_اسينسيو_ساوندكلاود_API_جلب_تراكس` | `sclib.asyncio.SoundcloudAPI.get_tracks` | دالة |
| `سكليب_اسينسيو_ساوندكلاود_API_جلب_كريدينتيالس` | `sclib.asyncio.SoundcloudAPI.get_credentials` | دالة |
| `سكليب_اسينسيو_ساوندكلاود_API_ريسولف` | `sclib.asyncio.SoundcloudAPI.resolve` | دالة |
| `سكليب_اسينسيو_فيتش_ساوندكلاود_كلينت_يد` | `sclib.asyncio.fetch_soundcloud_client_id` | دالة |
| `سكليب_اسينسيو_يبرينت` | `sclib.asyncio.eprint` | دالة |
| `سكليب_اسينسيو_يمبيد_ارتورك` | `sclib.asyncio.embed_artwork` | دالة |
| `سكليب_تزامن_بليليست` | `sclib.sync.Playlist` | دالة |
| `سكليب_تزامن_بليليست_كلين_اتريبوتيس` | `sclib.sync.Playlist.clean_attributes` | دالة |
| `سكليب_تزامن_تراك` | `sclib.sync.Track` | دالة |
| `سكليب_تزامن_تراك_اكتب_تراك_يد_3` | `sclib.sync.Track.write_track_id3` | دالة |
| `سكليب_تزامن_تراك_اكتب_مب_3_إلى` | `sclib.sync.Track.write_mp3_to` | دالة |
| `سكليب_تزامن_تراك_جلب_بروج_ورل` | `sclib.sync.Track.get_prog_url` | دالة |
| `سكليب_تزامن_تراك_جلب_تدفق_ورل` | `sclib.sync.Track.get_stream_url` | دالة |
| `سكليب_تزامن_تراك_كلين_اتريبوتيس` | `sclib.sync.Track.clean_attributes` | دالة |
| `سكليب_تزامن_جلب_باج` | `sclib.sync.get_page` | دالة |
| `سكليب_تزامن_جلب_سل_سيتينج` | `sclib.sync.get_ssl_setting` | دالة |
| `سكليب_تزامن_جلب_وبج_فروم` | `sclib.sync.get_obj_from` | دالة |
| `سكليب_تزامن_جلب_ورل` | `sclib.sync.get_url` | دالة |
| `سكليب_تزامن_ساوندكلاود_API` | `sclib.sync.SoundcloudAPI` | دالة |
| `سكليب_تزامن_ساوندكلاود_API_جلب_تراكس` | `sclib.sync.SoundcloudAPI.get_tracks` | دالة |
| `سكليب_تزامن_ساوندكلاود_API_جلب_كريدينتيالس` | `sclib.sync.SoundcloudAPI.get_credentials` | دالة |
| `سكليب_تزامن_ساوندكلاود_API_ريسولف` | `sclib.sync.SoundcloudAPI.resolve` | دالة |
| `سكليب_تزامن_ونسوبورتيد_فورمات_خطأ` | `sclib.sync.UnsupportedFormatError` | دالة |
| `سكليب_وتيل_جد_سكريبت_ورلس` | `sclib.util.find_script_urls` | دالة |
| `سكليب_وتيل_جد_كلينت_يد` | `sclib.util.find_client_id` | دالة |
| `سكليب_وتيل_جلب_لارج_ارتورك_ورل` | `sclib.util.get_large_artwork_url` | دالة |
| `سكليب_وتيل_يبرينت` | `sclib.util.eprint` | دالة |
| `سكليب_اسينسيو_بليليست_ريسولف_ثريشولد` | `sclib.asyncio.Playlist.RESOLVE_THRESHOLD` | ثابت |
| `سكليب_تزامن_SSL_فيريفي` | `sclib.sync.SSL_VERIFY` | ثابت |
| `سكليب_تزامن_بليليست_ريسولف_ثريشولد` | `sclib.sync.Playlist.RESOLVE_THRESHOLD` | ثابت |
| `سكليب_تزامن_تراك_تدفق_URL` | `sclib.sync.Track.STREAM_URL` | ثابت |
| `سكليب_تزامن_ساوندكلاود_API_TRACK_API_MAX_ريكويست_SIZE` | `sclib.sync.SoundcloudAPI.TRACK_API_MAX_REQUEST_SIZE` | ثابت |
| `سكليب_تزامن_ساوندكلاود_API_بروجريسيف_URL` | `sclib.sync.SoundcloudAPI.PROGRESSIVE_URL` | ثابت |
| `سكليب_تزامن_ساوندكلاود_API_تدفق_URL` | `sclib.sync.SoundcloudAPI.STREAM_URL` | ثابت |
| `سكليب_تزامن_ساوندكلاود_API_تراكس_URL` | `sclib.sync.SoundcloudAPI.TRACKS_URL` | ثابت |
| `سكليب_تزامن_ساوندكلاود_API_ريسولف_URL` | `sclib.sync.SoundcloudAPI.RESOLVE_URL` | ثابت |
| `سكليب_تزامن_ساوندكلاود_API_سيرتش_URL` | `sclib.sync.SoundcloudAPI.SEARCH_URL` | ثابت |
