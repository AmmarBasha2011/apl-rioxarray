# مكتبة rioxarray للغة APL

مكتبة rioxarray للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `rioxarray`.

## التثبيت

```
عمار مكتبة تحميل rioxarray
```

أو من داخل مشروعك:

```apl
استورد rioxarray
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `rioxarray`، فلازم تكون متسطبة:

```
pip install rioxarray
```

## الكلمات اللي بتضيفها

**41 عنصراً عربياً** (الدوال: 40، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريوكساري_راستير_اري_راستير_اري` | `rioxarray.raster_array.RasterArray` | دالة |
| `ريوكساري_راستير_اري_راستير_اري_إلى_راستير` | `rioxarray.raster_array.RasterArray.to_raster` | دالة |
| `ريوكساري_راستير_اري_راستير_اري_اكتب_نوداتا` | `rioxarray.raster_array.RasterArray.write_nodata` | دالة |
| `ريوكساري_راستير_اري_راستير_اري_حشو_بوكس` | `rioxarray.raster_array.RasterArray.pad_box` | دالة |
| `ريوكساري_راستير_اري_راستير_اري_حشو_كسي` | `rioxarray.raster_array.RasterArray.pad_xy` | دالة |
| `ريوكساري_راستير_اري_راستير_اري_ريبروجيكت` | `rioxarray.raster_array.RasterArray.reproject` | دالة |
| `ريوكساري_راستير_اري_راستير_اري_ريبروجيكت_طابق` | `rioxarray.raster_array.RasterArray.reproject_match` | دالة |
| `ريوكساري_راستير_اري_راستير_اري_ضبط_نوداتا` | `rioxarray.raster_array.RasterArray.set_nodata` | دالة |
| `ريوكساري_راستير_اري_راستير_اري_كليب` | `rioxarray.raster_array.RasterArray.clip` | دالة |
| `ريوكساري_راستير_اري_راستير_اري_كليب_بوكس` | `rioxarray.raster_array.RasterArray.clip_box` | دالة |
| `ريوكساري_راستير_اري_راستير_اري_ينتيربولات_نا` | `rioxarray.raster_array.RasterArray.interpolate_na` | دالة |
| `ريوكساري_راستير_داتاسيت_راستير_داتاسيت` | `rioxarray.raster_dataset.RasterDataset` | دالة |
| `ريوكساري_راستير_داتاسيت_راستير_داتاسيت_إلى_راستير` | `rioxarray.raster_dataset.RasterDataset.to_raster` | دالة |
| `ريوكساري_راستير_داتاسيت_راستير_داتاسيت_حشو_بوكس` | `rioxarray.raster_dataset.RasterDataset.pad_box` | دالة |
| `ريوكساري_راستير_داتاسيت_راستير_داتاسيت_ريبروجيكت` | `rioxarray.raster_dataset.RasterDataset.reproject` | دالة |
| `ريوكساري_راستير_داتاسيت_راستير_داتاسيت_ريبروجيكت_طابق` | `rioxarray.raster_dataset.RasterDataset.reproject_match` | دالة |
| `ريوكساري_راستير_داتاسيت_راستير_داتاسيت_كليب` | `rioxarray.raster_dataset.RasterDataset.clip` | دالة |
| `ريوكساري_راستير_داتاسيت_راستير_داتاسيت_كليب_بوكس` | `rioxarray.raster_dataset.RasterDataset.clip_box` | دالة |
| `ريوكساري_راستير_داتاسيت_راستير_داتاسيت_ينتيربولات_نا` | `rioxarray.raster_dataset.RasterDataset.interpolate_na` | دالة |
| `ريوكساري_راستير_وريتير_راستيريو_وريتير` | `rioxarray.raster_writer.RasterioWriter` | دالة |
| `ريوكساري_راستير_وريتير_راستيريو_وريتير_إلى_راستير` | `rioxarray.raster_writer.RasterioWriter.to_raster` | دالة |
| `ريوكساري_كرس_كرس_فروم_وسير_ينبوت` | `rioxarray.crs.crs_from_user_input` | دالة |
| `ريوكساري_كساري_بلوجين_راستيريو_باكيند` | `rioxarray.xarray_plugin.RasterioBackend` | دالة |
| `ريوكساري_كساري_بلوجين_راستيريو_باكيند_افتح_داتاسيت` | `rioxarray.xarray_plugin.RasterioBackend.open_dataset` | دالة |
| `ريوكساري_كساري_بلوجين_راستيريو_باكيند_جويس_كان_افتح` | `rioxarray.xarray_plugin.RasterioBackend.guess_can_open` | دالة |
| `ريوكساري_ميرج_راستيريو_داتاسيت_دوك` | `rioxarray.merge.RasterioDatasetDuck` | دالة |
| `ريوكساري_ميرج_راستيريو_داتاسيت_دوك_اقرأ` | `rioxarray.merge.RasterioDatasetDuck.read` | دالة |
| `ريوكساري_ميرج_راستيريو_داتاسيت_دوك_كولورماب` | `rioxarray.merge.RasterioDatasetDuck.colormap` | دالة |
| `ريوكساري_ميرج_ميرج_اريس` | `rioxarray.merge.merge_arrays` | دالة |
| `ريوكساري_ميرج_ميرج_داتاسيتس` | `rioxarray.merge.merge_datasets` | دالة |
| `ريوكساري_يكسيبتيونس_تو_كثير_ديمينسيونس` | `rioxarray.exceptions.TooManyDimensions` | دالة |
| `ريوكساري_يكسيبتيونس_ديمينسيون_خطأ` | `rioxarray.exceptions.DimensionError` | دالة |
| `ريوكساري_يكسيبتيونس_ديمينسيون_ميسينج_كوردينات_خطأ` | `rioxarray.exceptions.DimensionMissingCoordinateError` | دالة |
| `ريوكساري_يكسيبتيونس_ريو_كساري_خطأ` | `rioxarray.exceptions.RioXarrayError` | دالة |
| `ريوكساري_يكسيبتيونس_سينجل_فاريابل_داتاسيت` | `rioxarray.exceptions.SingleVariableDataset` | دالة |
| `ريوكساري_يكسيبتيونس_ميسينج_CRS` | `rioxarray.exceptions.MissingCRS` | دالة |
| `ريوكساري_يكسيبتيونس_ميسينج_سباتيال_ديمينسيون_خطأ` | `rioxarray.exceptions.MissingSpatialDimensionError` | دالة |
| `ريوكساري_يكسيبتيونس_نو_بيانات_ين_باوندس` | `rioxarray.exceptions.NoDataInBounds` | دالة |
| `ريوكساري_يكسيبتيونس_واحد_ديمينسيونال_راستير` | `rioxarray.exceptions.OneDimensionalRaster` | دالة |
| `ريوكساري_يكسيبتيونس_ينفاليد_ديمينسيون_وردير` | `rioxarray.exceptions.InvalidDimensionOrder` | دالة |
| `ريوكساري_راستير_داتاسيت_SKIP_ميسينج_سباتيال_DIMS` | `rioxarray.raster_dataset.SKIP_MISSING_SPATIAL_DIMS` | ثابت |
