// Corrected seasonal Landsat Collection 2 Level-2 export for Dhaka
// This script preserves the original project structure and does not overwrite prior exports.
// Sensor: Landsat 5 (2000-2011), Landsat 7 (2012), Landsat 8 (2013-2021),
// Landsat 9 (2022-2025).

var dhaka = ee.FeatureCollection(
  "projects/dhaka-green-space-thesis/assets/dhaka_boundary_shp"
);

var years = [2000, 2005, 2010, 2015, 2020, 2025];

function scaleSR(image) {
  var reflectanceBands = ['SR_B1', 'SR_B2', 'SR_B3', 'SR_B4', 'SR_B5', 'SR_B7'];
  return image.addBands(
    image.select(reflectanceBands).multiply(0.0000275).add(-0.2),
    null,
    true
  );
}

function maskLandsatQA(image) {
  var qa = image.select('QA_PIXEL');
  var fill = qa.bitwiseAnd(1 << 0).eq(0);
  var dilatedCloud = qa.bitwiseAnd(1 << 1).eq(0);
  var cloud = qa.bitwiseAnd(1 << 3).eq(0);
  var cloudShadow = qa.bitwiseAnd(1 << 4).eq(0);
  var snow = qa.bitwiseAnd(1 << 5).eq(0);
  var clear = fill.and(dilatedCloud).and(cloud).and(cloudShadow).and(snow);
  return image.updateMask(clear);
}

function maskMODISQA(image) {
  var qc = image.select('QC_Night');
  var bestAndGood = qc.bitwiseAnd(3).lte(1);
  return image.updateMask(bestAndGood);
}

function landsatCollection(year) {
  var product;
  var sensor;
  var nir;
  var swir;
  var red;
  var thermal;

  if (year <= 2011) {
    product = 'LANDSAT/LT05/C02/T1_L2';
    sensor = 'L5';
    nir = 'SR_B4';
    swir = 'SR_B5';
    red = 'SR_B3';
    thermal = 'ST_B6';
  } else if (year === 2012) {
    product = 'LANDSAT/LE07/C02/T1_L2';
    sensor = 'L7';
    nir = 'SR_B4';
    swir = 'SR_B5';
    red = 'SR_B3';
    thermal = 'ST_B6';
  } else if (year <= 2021) {
    product = 'LANDSAT/LC08/C02/T1_L2';
    sensor = 'L8';
    nir = 'SR_B5';
    swir = 'SR_B6';
    red = 'SR_B4';
    thermal = 'ST_B10';
  } else {
    product = 'LANDSAT/LC09/C02/T1_L2';
    sensor = 'L9';
    nir = 'SR_B5';
    swir = 'SR_B6';
    red = 'SR_B4';
    thermal = 'ST_B10';
  }

  return {
    imageCollection: ee.ImageCollection(product)
      .filterBounds(dhaka)
      .filterDate(ee.Date.fromYMD(year - 1, 12, 1),
                  ee.Date.fromYMD(year, 2, 28))
      .filter(ee.Filter.lt('CLOUD_COVER', 50))
      .map(maskLandsatQA)
      .map(scaleSR),
    sensor: sensor,
    nir: nir,
    swir: swir,
    red: red,
    thermal: thermal
  };
}

years.forEach(function(year) {
  var config = landsatCollection(year);
  var count = config.imageCollection.size();
  print('Year ' + year + ' ' + config.sensor + ':', count, 'QA-masked scenes');

  var validCount = ee.Algorithms.If(
    count.gt(0),
    count,
    ee.Number(0)
  );
  print('Valid scene count ' + year + ':', validCount);

  if (ee.Number(config.imageCollection.size()).getInfo() === 0) {
    print('No valid input scenes for ' + year + '; export skipped.');
    return;
  }

  var composite = config.imageCollection.median().clip(dhaka);

  var ndvi = composite.normalizedDifference([config.nir, config.red])
    .rename('NDVI');
  var ndbi = composite.normalizedDifference([config.swir, config.nir])
    .rename('NDBI');

  // Collection 2 Level-2 thermal scaling:
  // Kelvin = ST_Bx * 0.00341802 + 149.0
  // Celsius = Kelvin - 273.15
  var lst = composite.select(config.thermal)
    .multiply(0.00341802)
    .add(149.0)
    .subtract(273.15)
    .rename('LST');

  Export.image.toDrive({
    image: ndvi,
    description: 'NDVI_' + year + '_Collection2_corrected',
    folder: 'Dhaka_Collection2_Corrected',
    scale: 30,
    region: dhaka.geometry(),
    maxPixels: 1e13
  });

  Export.image.toDrive({
    image: ndbi,
    description: 'NDBI_' + year + '_Collection2_corrected',
    folder: 'Dhaka_Collection2_Corrected',
    scale: 30,
    region: dhaka.geometry(),
    maxPixels: 1e13
  });

  Export.image.toDrive({
    image: lst,
    description: 'LST_' + year + '_Collection2_corrected',
    folder: 'Dhaka_Collection2_Corrected',
    scale: 30,
    region: dhaka.geometry(),
    maxPixels: 1e13
  });
});

print('Corrected export scripts use a consistent December-February season.');
