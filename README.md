# Airbnb Scraper API

Scrape Airbnb with a JSON API. This repo has working Python examples for DataGuru's Airbnb scraper APIs: Airbnb Hotels Search, Airbnb Search, Airbnb Listing Reviews and Airbnb Property Details.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0012 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Airbnb APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Airbnb Hotels Search](#airbnb-hotels-search) | Search boutique and hotel listings on Airbnb with ratings, pricing, and availability. | $0.0012 | [https://dataguru.cc/apis/airbnb-hotels/](https://dataguru.cc/apis/airbnb-hotels/) |
| [Airbnb Search](#airbnb-search) | Search homes and vacation rentals on Airbnb by location, dates, and guests. | $0.0012 | [https://dataguru.cc/apis/airbnb-search/](https://dataguru.cc/apis/airbnb-search/) |
| [Airbnb Listing Reviews](#airbnb-listing-reviews) | Extract guest reviews, ratings, comments, and reviewer profiles for an Airbnb listing. | $0.02 | [https://dataguru.cc/apis/airbnb-reviews/](https://dataguru.cc/apis/airbnb-reviews/) |
| [Airbnb Property Details](#airbnb-property-details) | Get detailed listing info for an Airbnb home including title, price, bedrooms, rating, host, and amenities. | $0.02 | [https://dataguru.cc/apis/airbnb-details/](https://dataguru.cc/apis/airbnb-details/) |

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
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 60 requests/minute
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
  "query": "string",
  "url": "https://example.com/...",
  "page": 0,
  "adults": 0,
  "date_range": {
    "check_in": "string",
    "check_out": "string"
  },
  "total_hotels_available": 0,
  "hotels": [
    {
      "hotel_id": "1234567890",
      "room_listing_id": "1234567890",
      "url": "https://example.com/...",
      "hotel_name": "string",
      "location": "string",
      "room_name": "string",
      "room_type_disclaimer": "string",
      "rating": 0.0,
      "reviews_count": 0,
      "available_for_stay": false,
      "pricing": {
        "display_total": "string",
        "discounted_price": "string",
        "original_price": "string",
        "qualifier": "string",
        "price_breakdown": [
          {
            "description": "string",
            "price": "string"
          }
        ]
      },
      "latitude": 0.0,
      "longitude": 0.0,
      "badges": [
        "string"
      ],
      "promotions": [
        "string"
      ],
      "photos": [
        "https://example.com/..."
      ]
    }
  ],
  "error": "string",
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
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 60 requests/minute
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
  "query": "string",
  "url": "https://example.com/...",
  "page": 0,
  "check_in": "string",
  "check_out": "string",
  "total_results": 0,
  "results": [
    {
      "listing_id": "1234567890",
      "url": "https://example.com/...",
      "title": "string",
      "subtitle": "string",
      "rating": 0.0,
      "reviews_count": 0,
      "display_price": "string",
      "discounted_price": "string",
      "original_price": "string",
      "price_qualifier": "string",
      "latitude": 0.0,
      "longitude": 0.0,
      "badges": [
        "string"
      ],
      "photos": [
        "https://example.com/..."
      ]
    }
  ],
  "error": "string",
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
- Price: $0.02 per successful request ($20.00 per 1,000)
- Rate limit: 60 requests/minute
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
  "listing_id": "1234567890",
  "url": "https://example.com/...",
  "property_name": "string",
  "overall_rating": 0.0,
  "total_reviews": 0,
  "guest_reviews": {
    "cleanliness_rating": 0.0,
    "accuracy_rating": 0.0,
    "communication_rating": 0.0,
    "location_rating": 0.0,
    "check_in_rating": 0.0,
    "value_rating": 0.0,
    "rating_distribution": {},
    "guests_mention": [
      {
        "mention": "string",
        "count": 0
      }
    ],
    "first_page_reviews": [
      {
        "reviewer": "string",
        "location": "string",
        "rating": "string",
        "stay_info": "string",
        "room_stayed": "string",
        "comment": "string"
      }
    ]
  },
  "error": "string",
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
- Price: $0.02 per successful request ($20.00 per 1,000)
- Rate limit: 60 requests/minute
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
  "property_id": "1234567890",
  "url": "https://example.com/...",
  "title": "string",
  "description": "string",
  "property_type": "string",
  "rating_metrics": {
    "overall_rating": 0.0,
    "total_reviews": 0,
    "cleanliness_rating": 0.0,
    "accuracy_rating": 0.0,
    "check_in_rating": 0.0,
    "communication_rating": 0.0,
    "location_rating": 0.0,
    "value_rating": 0.0
  },
  "guests_mention": [
    {
      "mention": "string",
      "count": 0
    }
  ],
  "first_page_reviews": [
    {
      "reviewer": "string",
      "location": "string",
      "rating": "string",
      "stay_info": "string",
      "room_stayed": "string",
      "comment": "string"
    }
  ],
  "property_attributes": {
    "max_guest_capacity": 0,
    "bedroom_count": 0,
    "bed_count": 0,
    "bathroom_count": 0.0,
    "sleeping_arrangements": [
      {
        "room": "string",
        "beds": "string"
      }
    ],
    "amenity_checklist": {
      "wifi": false,
      "pool": false,
      "kitchen": false,
      "hot_tub": false,
      "ev_charger": false,
      "air_conditioning": false,
      "free_parking": false,
      "dedicated_workspace": false
    },
    "all_amenities": [
      "string"
    ],
    "house_rules": [
      "string"
    ]
  },
  "location": {
    "display_location": "string"
  },
  "host_or_hotel_management": {
    "name": "string",
    "superhost": false,
    "verified": false,
    "response_rate_pct": 0,
    "response_time": "string",
    "years_hosting": 0,
    "total_reviews": 0,
    "rating": 0.0,
    "profile_picture": "https://example.com/..."
  },
  "photos": [
    "https://example.com/..."
  ],
  "error": "string",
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
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
