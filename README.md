# GeoJSON to Charts

A FastAPI service that generates PNG charts from GeoJSON FeatureCollection data. It supports categorical bar charts, numeric histograms, time series plots, and polygon area distributions.

## Dev

* Install Docker
* Run the following commands:

```
$ bash docker-build.sh
$ bash docker-run.sh
```

The API should be accessible from: `http://0.0.0.0:8000`

## Samples

### Categorical Chart

```
POST /charts/categorical.png?prop=type

{
    "type":"FeatureCollection",
    "features":[
        {"type":"Feature","properties":{"type":"park"},"geometry":{"type":"Point","coordinates":[-77.02,38.9]}},
        {"type":"Feature","properties":{"type":"school"},"geometry":{"type":"Point","coordinates":[-77.03,38.91]}},
        {"type":"Feature","properties":{"type":"park"},"geometry":{"type":"Point","coordinates":[-77.01,38.92]}}
    ]
}
```

Result:

![](samples/Categorical_Chart.png)

### Numeric Histogram

```
POST /charts/hist.png?prop=pop&bins=10

{
  "type": "FeatureCollection",
  "features": [
    {"type":"Feature","properties":{"pop":1200},"geometry":{"type":"Point","coordinates":[-77.04,38.90]}},
    {"type":"Feature","properties":{"pop":850},"geometry":{"type":"Point","coordinates":[-77.03,38.91]}},
    {"type":"Feature","properties":{"pop":1450},"geometry":{"type":"Point","coordinates":[-77.02,38.92]}},
    {"type":"Feature","properties":{"pop":3000},"geometry":{"type":"Point","coordinates":[-77.01,38.93]}},
    {"type":"Feature","properties":{"pop":2300},"geometry":{"type":"Point","coordinates":[-77.00,38.94]}},
    {"type":"Feature","properties":{"pop":1750},"geometry":{"type":"Point","coordinates":[-76.99,38.95]}},
    {"type":"Feature","properties":{"pop":600},"geometry":{"type":"Point","coordinates":[-76.98,38.96]}},
    {"type":"Feature","properties":{"pop":980},"geometry":{"type":"Point","coordinates":[-76.97,38.97]}},
    {"type":"Feature","properties":{"pop":4100},"geometry":{"type":"Point","coordinates":[-76.96,38.98]}},
    {"type":"Feature","properties":{"pop":2600},"geometry":{"type":"Point","coordinates":[-76.95,38.99]}}
  ]
}
```

Result:

![](samples/Numeric_Histogram.png)

### Time Series

```
POST /charts/time.png?prop=timestamp&freq=D

{
  "type": "FeatureCollection",
  "features": [
    {"type":"Feature","properties":{"timestamp":"2025-08-01T10:15:00Z"},"geometry":{"type":"Point","coordinates":[-77.04,38.90]}},
    {"type":"Feature","properties":{"timestamp":"2025-08-01T14:45:00Z"},"geometry":{"type":"Point","coordinates":[-77.03,38.91]}},
    {"type":"Feature","properties":{"timestamp":"2025-08-02T09:00:00Z"},"geometry":{"type":"Point","coordinates":[-77.02,38.92]}},
    {"type":"Feature","properties":{"timestamp":"2025-08-02T11:30:00Z"},"geometry":{"type":"Point","coordinates":[-77.01,38.93]}},
    {"type":"Feature","properties":{"timestamp":"2025-08-03T08:20:00Z"},"geometry":{"type":"Point","coordinates":[-77.00,38.94]}},
    {"type":"Feature","properties":{"timestamp":"2025-08-05T12:00:00Z"},"geometry":{"type":"Point","coordinates":[-76.99,38.95]}},
    {"type":"Feature","properties":{"timestamp":"2025-08-05T15:20:00Z"},"geometry":{"type":"Point","coordinates":[-76.98,38.96]}},
    {"type":"Feature","properties":{"timestamp":"2025-08-06T07:05:00Z"},"geometry":{"type":"Point","coordinates":[-76.97,38.97]}},
    {"type":"Feature","properties":{"timestamp":"2025-08-06T19:40:00Z"},"geometry":{"type":"Point","coordinates":[-76.96,38.98]}},
    {"type":"Feature","properties":{"timestamp":"2025-08-07T13:50:00Z"},"geometry":{"type":"Point","coordinates":[-76.95,38.99]}}
  ]
}
```

Result:

![](samples/Time_Series.png)

### Area Histogram

```
POST /charts/area.png?units=km2&bins=20

{
  "type": "FeatureCollection",
  "features": [
    {
      "type":"Feature",
      "properties":{"name":"Rect A (medium)"},
      "geometry":{
        "type":"Polygon",
        "coordinates":[[
          [-77.10,38.90],[-77.00,38.90],[-77.00,39.00],
          [-77.10,39.00],[-77.10,38.90]
        ]]
      }
    },
    {
      "type":"Feature",
      "properties":{"name":"Rect B (large)"},
      "geometry":{
        "type":"Polygon",
        "coordinates":[[
          [-77.20,38.80],[-76.90,38.80],[-76.90,39.10],
          [-77.20,39.10],[-77.20,38.80]
        ]]
      }
    },
    {
      "type":"Feature",
      "properties":{"name":"Rect C (small)"},
      "geometry":{
        "type":"Polygon",
        "coordinates":[[
          [-77.05,38.92],[-77.02,38.92],[-77.02,38.95],
          [-77.05,38.95],[-77.05,38.92]
        ]]
      }
    }
  ]
}
```

Result:

![](samples/Area_Histogram.png)