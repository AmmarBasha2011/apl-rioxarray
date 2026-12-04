"""مولّد تلقائياً — مكتبة rioxarray لـ APL.

مكتبة rioxarray للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rioxarray، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RIOXARRAY_FUNCS = {
    "ريوكساري_راستير_اري_راستير_اري": "rioxarray.raster_array.RasterArray",
    "ريوكساري_راستير_اري_راستير_اري_إلى_راستير": "rioxarray.raster_array.RasterArray.to_raster",
    "ريوكساري_راستير_اري_راستير_اري_اكتب_نوداتا": "rioxarray.raster_array.RasterArray.write_nodata",
    "ريوكساري_راستير_اري_راستير_اري_حشو_بوكس": "rioxarray.raster_array.RasterArray.pad_box",
    "ريوكساري_راستير_اري_راستير_اري_حشو_كسي": "rioxarray.raster_array.RasterArray.pad_xy",
    "ريوكساري_راستير_اري_راستير_اري_ريبروجيكت": "rioxarray.raster_array.RasterArray.reproject",
    "ريوكساري_راستير_اري_راستير_اري_ريبروجيكت_طابق": "rioxarray.raster_array.RasterArray.reproject_match",
    "ريوكساري_راستير_اري_راستير_اري_ضبط_نوداتا": "rioxarray.raster_array.RasterArray.set_nodata",
    "ريوكساري_راستير_اري_راستير_اري_كليب": "rioxarray.raster_array.RasterArray.clip",
    "ريوكساري_راستير_اري_راستير_اري_كليب_بوكس": "rioxarray.raster_array.RasterArray.clip_box",
    "ريوكساري_راستير_اري_راستير_اري_ينتيربولات_نا": "rioxarray.raster_array.RasterArray.interpolate_na",
    "ريوكساري_راستير_داتاسيت_راستير_داتاسيت": "rioxarray.raster_dataset.RasterDataset",
    "ريوكساري_راستير_داتاسيت_راستير_داتاسيت_إلى_راستير": "rioxarray.raster_dataset.RasterDataset.to_raster",
    "ريوكساري_راستير_داتاسيت_راستير_داتاسيت_حشو_بوكس": "rioxarray.raster_dataset.RasterDataset.pad_box",
    "ريوكساري_راستير_داتاسيت_راستير_داتاسيت_ريبروجيكت": "rioxarray.raster_dataset.RasterDataset.reproject",
    "ريوكساري_راستير_داتاسيت_راستير_داتاسيت_ريبروجيكت_طابق": "rioxarray.raster_dataset.RasterDataset.reproject_match",
    "ريوكساري_راستير_داتاسيت_راستير_داتاسيت_كليب": "rioxarray.raster_dataset.RasterDataset.clip",
    "ريوكساري_راستير_داتاسيت_راستير_داتاسيت_كليب_بوكس": "rioxarray.raster_dataset.RasterDataset.clip_box",
    "ريوكساري_راستير_داتاسيت_راستير_داتاسيت_ينتيربولات_نا": "rioxarray.raster_dataset.RasterDataset.interpolate_na",
    "ريوكساري_راستير_وريتير_راستيريو_وريتير": "rioxarray.raster_writer.RasterioWriter",
    "ريوكساري_راستير_وريتير_راستيريو_وريتير_إلى_راستير": "rioxarray.raster_writer.RasterioWriter.to_raster",
    "ريوكساري_كرس_كرس_فروم_وسير_ينبوت": "rioxarray.crs.crs_from_user_input",
    "ريوكساري_كساري_بلوجين_راستيريو_باكيند": "rioxarray.xarray_plugin.RasterioBackend",
    "ريوكساري_كساري_بلوجين_راستيريو_باكيند_افتح_داتاسيت": "rioxarray.xarray_plugin.RasterioBackend.open_dataset",
    "ريوكساري_كساري_بلوجين_راستيريو_باكيند_جويس_كان_افتح": "rioxarray.xarray_plugin.RasterioBackend.guess_can_open",
    "ريوكساري_ميرج_راستيريو_داتاسيت_دوك": "rioxarray.merge.RasterioDatasetDuck",
    "ريوكساري_ميرج_راستيريو_داتاسيت_دوك_اقرأ": "rioxarray.merge.RasterioDatasetDuck.read",
    "ريوكساري_ميرج_راستيريو_داتاسيت_دوك_كولورماب": "rioxarray.merge.RasterioDatasetDuck.colormap",
    "ريوكساري_ميرج_ميرج_اريس": "rioxarray.merge.merge_arrays",
    "ريوكساري_ميرج_ميرج_داتاسيتس": "rioxarray.merge.merge_datasets",
    "ريوكساري_يكسيبتيونس_تو_كثير_ديمينسيونس": "rioxarray.exceptions.TooManyDimensions",
    "ريوكساري_يكسيبتيونس_ديمينسيون_خطأ": "rioxarray.exceptions.DimensionError",
    "ريوكساري_يكسيبتيونس_ديمينسيون_ميسينج_كوردينات_خطأ": "rioxarray.exceptions.DimensionMissingCoordinateError",
    "ريوكساري_يكسيبتيونس_ريو_كساري_خطأ": "rioxarray.exceptions.RioXarrayError",
    "ريوكساري_يكسيبتيونس_سينجل_فاريابل_داتاسيت": "rioxarray.exceptions.SingleVariableDataset",
    "ريوكساري_يكسيبتيونس_ميسينج_CRS": "rioxarray.exceptions.MissingCRS",
    "ريوكساري_يكسيبتيونس_ميسينج_سباتيال_ديمينسيون_خطأ": "rioxarray.exceptions.MissingSpatialDimensionError",
    "ريوكساري_يكسيبتيونس_نو_بيانات_ين_باوندس": "rioxarray.exceptions.NoDataInBounds",
    "ريوكساري_يكسيبتيونس_واحد_ديمينسيونال_راستير": "rioxarray.exceptions.OneDimensionalRaster",
    "ريوكساري_يكسيبتيونس_ينفاليد_ديمينسيون_وردير": "rioxarray.exceptions.InvalidDimensionOrder",
}

RIOXARRAY_CONSTS = {
    "ريوكساري_راستير_داتاسيت_SKIP_ميسينج_سباتيال_DIMS": "rioxarray.raster_dataset.SKIP_MISSING_SPATIAL_DIMS",
}

IMPORT_MODULES = ['rioxarray', 'rioxarray.crs', 'rioxarray.exceptions', 'rioxarray.merge', 'rioxarray.raster_array', 'rioxarray.raster_dataset', 'rioxarray.raster_writer', 'rioxarray.rioxarray', 'rioxarray.xarray_plugin']
IMPORT_CHECK = r"(?<![\w.])(?:rioxarray)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RIOXARRAY_HELP = [
    "# rioxarray - مكتبة rioxarray للغة APL",
]

_RIOXARRAY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rioxarray_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RIOXARRAY_CONSTS:
        return RIOXARRAY_CONSTS[word]
    if word in RIOXARRAY_FUNCS:
        return RIOXARRAY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RIOXARRAY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RIOXARRAY_TOKEN.sub(_rioxarray_replace, text)
