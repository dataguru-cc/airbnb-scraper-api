# Airbnb Scraper API

Scrape Airbnb with a JSON API. This repo has working Python examples for DataGuru's Airbnb scraper APIs: Airbnb Hotels Search, Airbnb Search, Airbnb Listing Reviews and Airbnb Property Details.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0008 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Airbnb APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Airbnb Hotels Search](#airbnb-hotels-search) | Search boutique and hotel listings on Airbnb with ratings, pricing, and availability. | $0.0008 | [https://dataguru.cc/apis/airbnb-hotels/](https://dataguru.cc/apis/airbnb-hotels/) |
| [Airbnb Search](#airbnb-search) | Search homes and vacation rentals on Airbnb by location, dates, and guests. | $0.0008 | [https://dataguru.cc/apis/airbnb-search/](https://dataguru.cc/apis/airbnb-search/) |
| [Airbnb Listing Reviews](#airbnb-listing-reviews) | Extract guest reviews, ratings, comments, and reviewer profiles for an Airbnb listing. | $0.0025 | [https://dataguru.cc/apis/airbnb-reviews/](https://dataguru.cc/apis/airbnb-reviews/) |
| [Airbnb Property Details](#airbnb-property-details) | Get detailed listing info for an Airbnb home including title, price, bedrooms, rating, host, and amenities. | $0.0025 | [https://dataguru.cc/apis/airbnb-details/](https://dataguru.cc/apis/airbnb-details/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/airbnb-scraper-api.git
cd airbnb-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py airbnb-hotels
```

## Examples

Every example covers all 4 Airbnb APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O airbnb.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Airbnb Hotels Search

Search boutique and hotel listings on Airbnb with ratings, pricing, and availability.

- Endpoint: `POST https://api.dataguru.cc/api/v1/airbnb/hotels`
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/airbnb-hotels/
- Documentation: https://dataguru.cc/documentation/airbnb-hotels/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `adults` | integer | no | Number of adult guests Default: `2`. |
| `check_in` | string | no | Check-in date (YYYY-MM-DD) |
| `check_out` | string | no | Check-out date (YYYY-MM-DD) |
| `destination` | string | yes | City or region, e.g. Paris, France |
| `page` | integer | no | Page number Default: `1`. |

**Response fields:** `query`, `url`, `page`, `adults`, `date_range`, `total_hotels_available`, `hotels`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/airbnb/hotels" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"destination": "Paris, France"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "query": "Paris, France",
  "url": "https://www.airbnb.com/s/Paris--France/homes?room_types%5B%5D=Hotel+room&adults=2&checkin=2027-01-15&checkout=2027-01-18",
  "page": 1,
  "adults": 2,
  "date_range": {
    "check_in": "2027-01-15",
    "check_out": "2027-01-18"
  },
  "total_hotels_available": 18,
  "hotels": [
    {
      "hotel_id": "1684804326998336976",
      "room_listing_id": "1663802454856894547",
      "url": "https://www.airbnb.com/rooms/1663802454856894547",
      "hotel_name": "Staycity Aparthotels Paris La Defense",
      "location": "Hotel in Courbevoie",
      "room_name": "Staycity Aparthotels Paris La Defense, Studio Apa.",
      "room_type_disclaimer": "This discount is available because you are staying for 3 days.",
      "rating": 4.78,
      "reviews_count": 120,
      "available_for_stay": true,
      "pricing": {
        "display_total": "$257 for 3 nights, originally $307",
        "discounted_price": "$257",
        "original_price": "$307",
        "qualifier": "for 3 nights",
        "price_breakdown": [
          {
            "description": "3 nights x $100.30",
            "price": "$300.89"
          },
          {
            "description": "Long stay discount",
            "price": "-$50.14"
          }
        ]
      },
      "latitude": 48.891,
      "longitude": 2.2555,
      "badges": [
        "Featured hotel"
      ],
      "promotions": [
        "+$37 Airbnb credit",
        "Free cancellation options"
      ],
      "photos": [
        "https://a0.muscache.com/im/pictures/BnbProperty/BnbProperty-1684804326998336976/original/d404ac4f-e059-4ecf-8a4e-c037cbb998d0.jpeg",
        "https://a0.muscache.com/im/pictures/BnbProperty/BnbProperty-1684804326998336976/original/68c1bcdf-a855-4f1f-ae21-5db62e9147fe.jpeg",
        "https://a0.muscache.com/im/pictures/BnbProperty/BnbProperty-1684804326998336976/original/559d5343-d6f9-4ee4-b35b-976f5ff19e31.jpeg",
        "https://a0.muscache.com/im/pictures/BnbProperty/BnbProperty-1684804326998336976/original/c7291089-e727-4d70-90f4-6454ceffb2f6.jpeg",
        "https://a0.muscache.com/im/pictures/BnbProperty/BnbProperty-1684804326998336976/original/64353835-d1bf-4405-ad5c-2b03d6b7414d.jpeg"
      ]
    },
    {
      "hotel_id": "1608222363883886785",
      "room_listing_id": "1268079887316004260",
      "url": "https://www.airbnb.com/rooms/1268079887316004260",
      "hotel_name": "Lilas Blanc",
      "location": "Hotel in 15th Arrondissement",
      "room_name": "Lilas Blanc, Comfort Room",
      "room_type_disclaimer": "Comfort Room",
      "rating": 4.66,
      "reviews_count": 663,
      "available_for_stay": true,
      "pricing": {
        "display_total": "$437 for 3 nights",
        "discounted_price": null,
        "original_price": null,
        "qualifier": "for 3 nights",
        "price_breakdown": [
          {
            "description": "3 nights x $133.48",
            "price": "$400.43"
          },
          {
            "description": "Resort fee",
            "price": "$35.64"
          }
        ]
      },
      "latitude": 48.8483,
      "longitude": 2.2983,
      "badges": [
        "Featured hotel"
      ],
      "promotions": [
        "+$60 Airbnb credit",
        "Pay $0 today",
        "Free cancellation"
      ],
      "photos": [
        "https://a0.muscache.com/im/pictures/BnbProperty/BnbProperty-1608222363883886785/original/37b6f161-6437-4f85-9ee5-d43411bb2fa6.jpeg",
        "https://a0.muscache.com/im/pictures/BnbProperty/BnbProperty-1608222363883886785/original/8ba88c30-beef-4995-a711-081d9de47a7d.jpeg",
        "https://a0.muscache.com/im/pictures/BnbProperty/BnbProperty-1608222363883886785/original/5d2c858c-f935-4a30-991f-a3dfd66ecc73.jpeg",
        "https://a0.muscache.com/im/pictures/BnbProperty/BnbProperty-1608222363883886785/original/1c4351b9-d0b4-4f2c-ac9c-71a79d81dcd9.jpeg",
        "https://a0.muscache.com/im/pictures/BnbProperty/BnbProperty-1608222363883886785/original/cce6b824-3ea9-4b19-865e-6cf1b9b0e1ea.jpeg"
      ]
    },
    {
      "hotel_id": "1639144382188417712",
      "room_listing_id": "1608075935866617920",
      "url": "https://www.airbnb.com/rooms/1608075935866617920",
      "hotel_name": "Hotel Beaugency",
      "location": "Hotel in 7th Arrondissement",
      "room_name": "Hotel Beaugency, The classic double",
      "room_type_disclaimer": "The classic double",
      "rating": 4.73,
      "reviews_count": 147,
      "available_for_stay": true,
      "pricing": {
        "display_total": "$565 for 3 nights",
        "discounted_price": null,
        "original_price": null,
        "qualifier": "for 3 nights",
        "price_breakdown": [
          {
            "description": "3 nights x $176.13",
            "price": "$528.38"
          },
          {
            "description": "Resort fee",
            "price": "$35.64"
          }
        ]
      },
      "latitude": 48.8567,
      "longitude": 2.3073,
      "badges": [
        "Featured hotel"
      ],
      "promotions": [
        "+$79 Airbnb credit",
        "Pay $0 today",
        "Free cancellation"
      ],
      "photos": [
        "https://a0.muscache.com/im/pictures/BnbProperty/BnbProperty-1639144382188417712/original/a43df998-2f0f-4ee7-a673-08787a722361.jpeg",
        "https://a0.muscache.com/im/pictures/BnbProperty/BnbProperty-1639144382188417712/original/5f56156e-6c6f-4172-bf1c-4a8b258a92fe.jpeg",
        "https://a0.muscache.com/im/pictures/BnbProperty/BnbProperty-1639144382188417712/original/9232f797-020d-4f41-81bb-836ac69ccd67.jpeg",
        "https://a0.muscache.com/im/pictures/BnbProperty/BnbProperty-1639144382188417712/original/b10958fb-eb80-4645-a117-6c7e0b140bdd.jpeg",
        "https://a0.muscache.com/im/pictures/BnbProperty/BnbProperty-1639144382188417712/original/fb956ce0-52a9-45c5-bd73-98c50df165bf.jpeg"
      ]
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Airbnb Hotels Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Airbnb Search

Search homes and vacation rentals on Airbnb by location, dates, and guests.

- Endpoint: `POST https://api.dataguru.cc/api/v1/airbnb/search`
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/airbnb-search/
- Documentation: https://dataguru.cc/documentation/airbnb-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `check_in` | string | no | Check-in date (YYYY-MM-DD) |
| `check_out` | string | no | Check-out date (YYYY-MM-DD) |
| `page` | integer | no | Results page number Default: `1`. |
| `query` | string | yes | City, state, or address to search, e.g. Orlando, FL |

**Response fields:** `query`, `url`, `page`, `check_in`, `check_out`, `total_results`, `results`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/airbnb/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "Orlando"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "query": "Orlando, FL",
  "url": "https://www.airbnb.com/s/Orlando--FL/homes?room_types%5B%5D=Entire+home%2Fapt&checkin=2027-01-15&checkout=2027-01-18",
  "page": 1,
  "check_in": "2027-01-15",
  "check_out": "2027-01-18",
  "total_results": 18,
  "results": [
    {
      "listing_id": "4806365",
      "url": "https://www.airbnb.com/rooms/4806365",
      "title": "Condo in Kissimmee",
      "subtitle": "Resort villa with a jacuzzi, pools, a water park, and a fully equipped kitchen",
      "rating": 4.87,
      "reviews_count": 613,
      "display_price": "$256 for 3 nights, originally $360",
      "discounted_price": "$256",
      "original_price": "$360",
      "price_qualifier": "for 3 nights",
      "latitude": 28.32996,
      "longitude": -81.59747,
      "badges": [
        "Guest favorite"
      ],
      "photos": [
        "https://a0.muscache.com/im/pictures/1c92a0e1-ef4f-439d-8d66-e25d6eacdc7f.jpg",
        "https://a0.muscache.com/im/pictures/c055dbc3-4d97-4fb5-9b0a-c3750226a37d.jpg",
        "https://a0.muscache.com/im/pictures/ad8b4a00-caf9-4a15-af0b-311b9e6fb280.jpg",
        "https://a0.muscache.com/im/pictures/4b8e44ed-22c1-436c-a291-513978d9f062.jpg",
        "https://a0.muscache.com/im/pictures/b038c05b-3003-4047-81e4-c21c2f35bfbf.jpg"
      ]
    },
    {
      "listing_id": "963623512870881244",
      "url": "https://www.airbnb.com/rooms/963623512870881244",
      "title": "Tiny home in Kissimmee",
      "subtitle": "Brand-new 2BR/2BA tiny home, with a pool, a clubhouse, and free parking",
      "rating": 4.95,
      "reviews_count": 132,
      "display_price": "$352 for 3 nights, originally $387",
      "discounted_price": "$352",
      "original_price": "$387",
      "price_qualifier": "for 3 nights",
      "latitude": 28.3274,
      "longitude": -81.3891,
      "badges": [
        "Guest favorite"
      ],
      "photos": [
        "https://a0.muscache.com/im/pictures/hosting/Hosting-U3RheVN1cHBseUxpc3Rpbmc6OTYzNjIzNTEyODcwODgxMjQ0/original/2c26adb5-8f40-48b9-b103-ab66b3a23854.jpeg",
        "https://a0.muscache.com/im/pictures/hosting/Hosting-963623512870881244/original/47cdd994-8d3a-4cbb-91e6-97785682fc1a.png",
        "https://a0.muscache.com/im/pictures/hosting/Hosting-963623512870881244/original/b94be6dd-9820-4bda-aff9-9974c5440817.png",
        "https://a0.muscache.com/im/pictures/hosting/Hosting-U3RheVN1cHBseUxpc3Rpbmc6OTYzNjIzNTEyODcwODgxMjQ0/original/26e2322b-abe1-4935-a29e-a9be7c09880f.jpeg",
        "https://a0.muscache.com/im/pictures/hosting/Hosting-U3RheVN1cHBseUxpc3Rpbmc6OTYzNjIzNTEyODcwODgxMjQ0/original/267c4b60-a231-4378-8e13-82b83b80c9fe.jpeg"
      ]
    },
    {
      "listing_id": "23066558",
      "url": "https://www.airbnb.com/rooms/23066558",
      "title": "Condo in Kissimmee",
      "subtitle": "Resort stay with a pool, a jetted tub, free parking, and a work desk",
      "rating": 4.72,
      "reviews_count": 238,
      "display_price": "$220 for 3 nights, originally $318",
      "discounted_price": "$220",
      "original_price": "$318",
      "price_qualifier": "for 3 nights",
      "latitude": 28.3315,
      "longitude": -81.5967,
      "badges": [
        "Superhost"
      ],
      "photos": [
        "https://a0.muscache.com/im/pictures/82eb352d-3126-432d-9e77-80e2a883f1e6.jpg",
        "https://a0.muscache.com/im/pictures/a8bf825f-e450-4e47-9c3d-e3e32667ff24.jpg",
        "https://a0.muscache.com/im/pictures/79a07c8c-c723-4a8d-8b3e-b08f85d222d9.jpg",
        "https://a0.muscache.com/im/pictures/ef258bcf-8231-4e72-9c78-6fba9e96eac2.jpg",
        "https://a0.muscache.com/im/pictures/3a3a6832-9ff0-4af1-8e77-a3c53bdfbd77.jpg"
      ]
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Airbnb Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Airbnb Listing Reviews

Extract guest reviews, ratings, comments, and reviewer profiles for an Airbnb listing.

- Endpoint: `POST https://api.dataguru.cc/api/v1/airbnb/reviews`
- Price: $0.0025 per successful request ($2.50 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/airbnb-reviews/
- Documentation: https://dataguru.cc/documentation/airbnb-reviews/

The examples find the `target` with [Airbnb Search](#airbnb-search) first, then pass it to this API. Both calls are billed.

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `target` | string | yes | Airbnb listing URL or listing ID |

**Response fields:** `listing_id`, `url`, `property_name`, `overall_rating`, `total_reviews`, `guest_reviews`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/airbnb/reviews" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "URL_FROM_SEARCH"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "listing_id": "49427482",
  "url": "https://www.airbnb.com/rooms/49427482",
  "property_name": "Super Mario's Sky Suite - Epic Universe 3 BD SUITE",
  "overall_rating": 4.96,
  "total_reviews": 205,
  "guest_reviews": {
    "cleanliness_rating": 5.0,
    "accuracy_rating": 5.0,
    "communication_rating": 4.9,
    "location_rating": 5.0,
    "check_in_rating": 5.0,
    "value_rating": 4.9,
    "rating_distribution": {
      "5": 0.9658536585365853,
      "4": 0.024390243902439025,
      "3": 0.00975609756097561,
      "2": 0,
      "1": 0
    },
    "guests_mention": [
      {
        "mention": "Family",
        "count": 76
      },
      {
        "mention": "Pool",
        "count": 26
      }
    ],
    "first_page_reviews": [
      {
        "reviewer": "Alex",
        "location": "Austin, Texas",
        "rating": "5 stars",
        "stay_info": "2 weeks ago · Stayed with kids",
        "room_stayed": "",
        "comment": "We had an absolutely amazing 5-day stay at this condo! Everything exceeded our expectations—the place was spotless, super comfortable, and had everything we needed… We had an absolutely amazing 5-day stay at this condo! Everything exceeded our expectations—the place was spotless, super comfortable, and had everything we needed to feel right at home. Great location, smooth check-in, and wonderful…"
      },
      {
        "reviewer": "Christi",
        "location": "3 years on Airbnb",
        "rating": "5 stars",
        "stay_info": "6 days ago · Stayed a few nights",
        "room_stayed": "",
        "comment": "This condo was so cute & exceptionally clean! It was 15-20 mins from all the Disney parks, had food places, Publix, coffee, whatever you need within walking distance. Victor was so nice… This condo was so cute & exceptionally clean! It was 15-20 mins from all the Disney parks, had food places, Publix, coffee, whatever you need within walking distance. Victor was so nice & responsive! My boys…"
      }
    ]
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Airbnb Listing Reviews",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Airbnb Property Details

Get detailed listing info for an Airbnb home including title, price, bedrooms, rating, host, and amenities.

- Endpoint: `POST https://api.dataguru.cc/api/v1/airbnb/details`
- Price: $0.0025 per successful request ($2.50 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/airbnb-details/
- Documentation: https://dataguru.cc/documentation/airbnb-details/

The examples find the `target` with [Airbnb Search](#airbnb-search) first, then pass it to this API. Both calls are billed.

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `target` | string | yes | Airbnb listing URL or listing ID |

**Response fields:** `property_id`, `url`, `title`, `description`, `property_type`, `rating_metrics`, `guests_mention`, `first_page_reviews`, `property_attributes`, `location`, `host_or_hotel_management`, `photos`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/airbnb/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "URL_FROM_SEARCH"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "property_id": "49427482",
  "url": "https://www.airbnb.com/rooms/49427482",
  "title": "Super Mario's Sky Suite - Epic Universe 3 BD SUITE",
  "description": "Dec 15, 2026 · Entire condo · Welcome to your ultimate Nintendo getaway where every room is artfully and thoughtfully designed with a unique Super Mario theme. From custom decor...",
  "property_type": "Entire condo in Orlando, Florida",
  "rating_metrics": {
    "overall_rating": 4.96,
    "total_reviews": 205,
    "cleanliness_rating": 5.0,
    "accuracy_rating": 5.0,
    "check_in_rating": 5.0,
    "communication_rating": 4.9,
    "location_rating": 5.0,
    "value_rating": 4.9
  },
  "guests_mention": [
    {
      "mention": "Family",
      "count": 76
    },
    {
      "mention": "Pool",
      "count": 26
    },
    {
      "mention": "Decor",
      "count": 42
    }
  ],
  "first_page_reviews": [
    {
      "reviewer": "Alex",
      "location": "Austin, Texas",
      "rating": "5 stars",
      "stay_info": "2 weeks ago · Stayed with kids",
      "room_stayed": "",
      "comment": "We had an absolutely amazing 5-day stay at this condo! Everything exceeded our expectations—the place was spotless, super comfortable, and had everything we needed… We had an absolutely amazing 5-day stay at this condo! Everything exceeded our expectations—the place was spotless, super comfortable, and had everything we needed to feel right at home. Great location, smooth check-in, and wonderful…"
    },
    {
      "reviewer": "Christi",
      "location": "3 years on Airbnb",
      "rating": "5 stars",
      "stay_info": "6 days ago · Stayed a few nights",
      "room_stayed": "",
      "comment": "This condo was so cute & exceptionally clean! It was 15-20 mins from all the Disney parks, had food places, Publix, coffee, whatever you need within walking distance. Victor was so nice… This condo was so cute & exceptionally clean! It was 15-20 mins from all the Disney parks, had food places, Publix, coffee, whatever you need within walking distance. Victor was so nice & responsive! My boys…"
    },
    {
      "reviewer": "Ryan",
      "location": "Port Charlotte, Florida",
      "rating": "5 stars",
      "stay_info": "October 2026 · Stayed with kids",
      "room_stayed": "",
      "comment": "Amazing! The whole place was very well thought out for its Mario theme. Our 6 year old was so happy. Highly recommend."
    }
  ],
  "property_attributes": {
    "max_guest_capacity": 6,
    "bedroom_count": 3,
    "bed_count": 4,
    "bathroom_count": 2.0,
    "sleeping_arrangements": [
      {
        "room": "Bedroom 1",
        "beds": "1 king bed"
      },
      {
        "room": "Bedroom 2",
        "beds": "1 king bed"
      }
    ],
    "amenity_checklist": {
      "wifi": true,
      "pool": true,
      "kitchen": true,
      "hot_tub": false,
      "ev_charger": false,
      "air_conditioning": true,
      "free_parking": true,
      "dedicated_workspace": true
    },
    "all_amenities": [
      "Courtyard view",
      "Garden view",
      "Lake access",
      "Kitchen",
      "Wifi"
    ],
    "house_rules": [
      "Up to 6 overnight guests",
      "No pets",
      "No smoking: Including vaping and e-cigarettes",
      "No parties or events",
      "During the stay: Before checkout, please make sure all dishes are washed.\nTrash is picked up daily in the afternoon—simply place your trash in the large brown bin located just outside the front door. To help maintain cleanliness, please avoid leaving excessive trash. If there is more than one standard 13-gallon bag of trash, it is considered excessive and should be removed by the guest. Any…"
    ]
  },
  "location": {
    "display_location": "Orlando, Florida, United States"
  },
  "host_or_hotel_management": {
    "name": "Victor",
    "superhost": true,
    "verified": true,
    "response_rate_pct": 94,
    "response_time": "Responds within an hour",
    "years_hosting": 5,
    "total_reviews": 205,
    "rating": 4.96,
    "profile_picture": "https://a0.muscache.com/im/pictures/user/d0617159-6f25-4a52-a9d6-c6798cf3640d.jpg"
  },
  "photos": [
    "https://a0.muscache.com/im/pictures/hosting/Hosting-U3RheVN1cHBseUxpc3Rpbmc6NDk0Mjc0ODI=/original/e0260f9f-8c89-41e7-a6ee-60c3ffa1bb9f.jpeg",
    "https://a0.muscache.com/im/pictures/hosting/Hosting-U3RheVN1cHBseUxpc3Rpbmc6NDk0Mjc0ODI=/original/9a3a159b-d780-4e1b-ac2e-3e0869c9d8ae.jpeg",
    "https://a0.muscache.com/im/pictures/hosting/Hosting-U3RheVN1cHBseUxpc3Rpbmc6NDk0Mjc0ODI=/original/f54a45e8-fbb9-49a5-b0a5-5f34dec44c1c.jpeg",
    "https://a0.muscache.com/im/pictures/hosting/Hosting-U3RheVN1cHBseUxpc3Rpbmc6NDk0Mjc0ODI=/original/58830300-fd2e-4576-a173-98a6f1911247.jpeg",
    "https://a0.muscache.com/im/pictures/hosting/Hosting-U3RheVN1cHBseUxpc3Rpbmc6NDk0Mjc0ODI=/original/ace444a9-13c2-40ca-893f-8e6b66f0165a.jpeg"
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Airbnb Property Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
