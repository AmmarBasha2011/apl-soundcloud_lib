"""مولّد تلقائياً — مكتبة soundcloud_lib لـ APL.

مكتبة soundcloud_lib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sclib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SOUNDCLOUD_LIB_FUNCS = {
    "سكليب_اسينسيو_بليليست": "sclib.asyncio.Playlist",
    "سكليب_اسينسيو_بليليست_إلى_قاموس": "sclib.asyncio.Playlist.to_dict",
    "سكليب_اسينسيو_بليليست_كلين_اتريبوتيس": "sclib.asyncio.Playlist.clean_attributes",
    "سكليب_اسينسيو_تراك": "sclib.asyncio.Track",
    "سكليب_اسينسيو_تراك_إلى_قاموس": "sclib.asyncio.Track.to_dict",
    "سكليب_اسينسيو_تراك_اكتب_مب_3_إلى": "sclib.asyncio.Track.write_mp3_to",
    "سكليب_اسينسيو_تراك_جلب_تدفق_ورل": "sclib.asyncio.Track.get_stream_url",
    "سكليب_اسينسيو_جلب_ريساورك": "sclib.asyncio.get_resource",
    "سكليب_اسينسيو_جلب_وبج_فروم": "sclib.asyncio.get_obj_from",
    "سكليب_اسينسيو_ساوندكلاود_API": "sclib.asyncio.SoundcloudAPI",
    "سكليب_اسينسيو_ساوندكلاود_API_جلب_تراكس": "sclib.asyncio.SoundcloudAPI.get_tracks",
    "سكليب_اسينسيو_ساوندكلاود_API_جلب_كريدينتيالس": "sclib.asyncio.SoundcloudAPI.get_credentials",
    "سكليب_اسينسيو_ساوندكلاود_API_ريسولف": "sclib.asyncio.SoundcloudAPI.resolve",
    "سكليب_اسينسيو_فيتش_ساوندكلاود_كلينت_يد": "sclib.asyncio.fetch_soundcloud_client_id",
    "سكليب_اسينسيو_يبرينت": "sclib.asyncio.eprint",
    "سكليب_اسينسيو_يمبيد_ارتورك": "sclib.asyncio.embed_artwork",
    "سكليب_تزامن_بليليست": "sclib.sync.Playlist",
    "سكليب_تزامن_بليليست_كلين_اتريبوتيس": "sclib.sync.Playlist.clean_attributes",
    "سكليب_تزامن_تراك": "sclib.sync.Track",
    "سكليب_تزامن_تراك_اكتب_تراك_يد_3": "sclib.sync.Track.write_track_id3",
    "سكليب_تزامن_تراك_اكتب_مب_3_إلى": "sclib.sync.Track.write_mp3_to",
    "سكليب_تزامن_تراك_جلب_بروج_ورل": "sclib.sync.Track.get_prog_url",
    "سكليب_تزامن_تراك_جلب_تدفق_ورل": "sclib.sync.Track.get_stream_url",
    "سكليب_تزامن_تراك_كلين_اتريبوتيس": "sclib.sync.Track.clean_attributes",
    "سكليب_تزامن_جلب_باج": "sclib.sync.get_page",
    "سكليب_تزامن_جلب_سل_سيتينج": "sclib.sync.get_ssl_setting",
    "سكليب_تزامن_جلب_وبج_فروم": "sclib.sync.get_obj_from",
    "سكليب_تزامن_جلب_ورل": "sclib.sync.get_url",
    "سكليب_تزامن_ساوندكلاود_API": "sclib.sync.SoundcloudAPI",
    "سكليب_تزامن_ساوندكلاود_API_جلب_تراكس": "sclib.sync.SoundcloudAPI.get_tracks",
    "سكليب_تزامن_ساوندكلاود_API_جلب_كريدينتيالس": "sclib.sync.SoundcloudAPI.get_credentials",
    "سكليب_تزامن_ساوندكلاود_API_ريسولف": "sclib.sync.SoundcloudAPI.resolve",
    "سكليب_تزامن_ونسوبورتيد_فورمات_خطأ": "sclib.sync.UnsupportedFormatError",
    "سكليب_وتيل_جد_سكريبت_ورلس": "sclib.util.find_script_urls",
    "سكليب_وتيل_جد_كلينت_يد": "sclib.util.find_client_id",
    "سكليب_وتيل_جلب_لارج_ارتورك_ورل": "sclib.util.get_large_artwork_url",
    "سكليب_وتيل_يبرينت": "sclib.util.eprint",
}

SOUNDCLOUD_LIB_CONSTS = {
    "سكليب_اسينسيو_بليليست_ريسولف_ثريشولد": "sclib.asyncio.Playlist.RESOLVE_THRESHOLD",
    "سكليب_تزامن_SSL_فيريفي": "sclib.sync.SSL_VERIFY",
    "سكليب_تزامن_بليليست_ريسولف_ثريشولد": "sclib.sync.Playlist.RESOLVE_THRESHOLD",
    "سكليب_تزامن_تراك_تدفق_URL": "sclib.sync.Track.STREAM_URL",
    "سكليب_تزامن_ساوندكلاود_API_TRACK_API_MAX_ريكويست_SIZE": "sclib.sync.SoundcloudAPI.TRACK_API_MAX_REQUEST_SIZE",
    "سكليب_تزامن_ساوندكلاود_API_بروجريسيف_URL": "sclib.sync.SoundcloudAPI.PROGRESSIVE_URL",
    "سكليب_تزامن_ساوندكلاود_API_تدفق_URL": "sclib.sync.SoundcloudAPI.STREAM_URL",
    "سكليب_تزامن_ساوندكلاود_API_تراكس_URL": "sclib.sync.SoundcloudAPI.TRACKS_URL",
    "سكليب_تزامن_ساوندكلاود_API_ريسولف_URL": "sclib.sync.SoundcloudAPI.RESOLVE_URL",
    "سكليب_تزامن_ساوندكلاود_API_سيرتش_URL": "sclib.sync.SoundcloudAPI.SEARCH_URL",
}

IMPORT_MODULES = ['sclib', 'sclib.asyncio', 'sclib.sync', 'sclib.util']
IMPORT_CHECK = r"(?<![\w.])(?:sclib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SOUNDCLOUD_LIB_HELP = [
    "# soundcloud_lib - مكتبة soundcloud_lib للغة APL",
]

_SOUNDCLOUD_LIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _soundcloud_lib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SOUNDCLOUD_LIB_CONSTS:
        return SOUNDCLOUD_LIB_CONSTS[word]
    if word in SOUNDCLOUD_LIB_FUNCS:
        return SOUNDCLOUD_LIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SOUNDCLOUD_LIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SOUNDCLOUD_LIB_TOKEN.sub(_soundcloud_lib_replace, text)
