Native API Methods/Endpoints
Following section lists all the available API methods and endpoints for Anstrex Native Ad Intelligence product.



POST
/product/native/get/creatives
Creatives

This method returns a page of creatives with relevant information. Each page contains 25 creatives. Returned results can be filtered using query parameters as described below.

Queries for search and filters are defined by scope and value as shown in the following table:

Scope	Explanation	Allowed Values
ad_network	The advertising network that the creative was seen under.	Discrete text strings as defined here. Multiple values may be added as an array.
device	The type of device the creative targeted.	Following values are available Desktop and Mobile. Multiple values may be added as an array.
type	The type of the creative targeted.	Following values are available image and video.
geo	The target country code	2 letter ISO country code as defined here. Multiple values may be added as an array.
category	The category name the creative was assigned to	Available category names are defined here. Multiple values may be added as an array.
language	The detected language for the creative	2 letter ISO country code as defined here. Multiple values may be added as an array.
publisher_domain	The publisher domain name	Fully Qualified Domain Names such as cnn.com. Multiple values may be added as an array.
aff_network	The name of the affiliate network whose offer the creative was found to promote	Discrete affiliate network names such as ClickBank. Full list available here. Multiple values may be added as an array.
aff_tracker	The tracking platform that was associated with the creative	Discrete tracking platform name such as Voluum. Full list available here. Multiple values may be added as an array.
technology	The technlogies found on the landing page for the creative	Discrete tracking platform name such as Shopify. Full list available here. Multiple values may be added as an array.
url_chains	The url redirects that were observed for the creative while reaching the landing page (inbound url chain) and analyzing the outbound links on the landing page (outbound url chain)	An alphanumeric string that might match with FQDN, URL path or URL Query Parameters.
publisher_widget	Publisher widget also known as widget ID are numerical identification values assigned by the advertising network for each ad unit on the publisher site.	Numerical string
lp_domain	Domain name of the landing page associated with the creative.	Fully Qualified Domain Name such as geico.com
landing_page_url	Full landing page URL that is associated with the creative	An alphanumeric string that might match with FQDN, URL path or URL Query Parameters.
translate_text	English translation of the creative title text if the language was not found to be English. This helps you to easily search creatives that may not be in the language known to you.	Alphanumeric String
creative_title	Creative title text	Alphanumeric String
creative_first_seen    	The date when the creative was first observed in the system.	Date in YYYY-MM-DD format.
creative_last_seen    	The date when the creative was last observed in the system.	Date in YYYY-MM-DD format.
It is also possible to use the slider variation of data filtering, in which you can set the field value_from(*) and value_to(*):

Scope	Explanation	Allowed Values From	Allowed Values To
duration	Minimum duration in days for the creative	Numeric	Numeric
ad_strength	Ad Strength value of the creative	Numeric	Numeric
ad_gravity	Ad Gravity value of the creative	Numeric	Numeric
In addition, you can join various queries using and or operators. Complex boolean queries may be performed using nested json architecture.

For date fields like creative_first_seen and creative_last_seen, specialized operators allow specific date filtering:

eq (equals): Matches dates that are exactly equal to the specified date.

gt (greater than): Matches dates that are later than the specified date.

lt (less than): Matches dates that are earlier than the specified date.

gte (greater than or equal to): Matches dates that are on or after the specified date.

lte (less than or equal to): Matches dates that are on or before the specified date.

The results may be sorted by specifying one of the following sort methods:

'ad_strength_asc'
'ad_strength_desc'
'creative_first_seen_asc'
'creative_first_seen_desc'
'creative_last_seen_asc'
'creative_last_seen_desc'
'gravity_asc'
'gravity_desc'
'duration_asc'
'duration_desc'
REQUEST COST: 1 Unit Per Page
Parameters
Cancel
Name	Description
Accept
string
(header)
application/json
Content-Type
string
(header)
application/json
Request body

application/json
{
  "search": [
    {
      "scope": "creative_title",
      "value": "Omnia Leather",
      "operator_type": "or"
    },
    {
      "scope": "device",
      "value": "Mobile",
      "operator_type": "or"
    }
  ],
  "sort": "ad_strength_asc",
  "page": 1
}
Execute
Responses
Code	Description	Links
200	
OK

Media type

application/json
Controls Accept header.
Examples

Get creatives by slider filters
Example Value
Schema
{
  "creative_data": {
    "0": {
      "creative_id": 3523381870,
      "creative_title": "Experts Reveal the Worst Foods to Eat in the Morning",
      "translate_creative_title": "",
      "lp_domain": "healthnatural.co.uk",
      "ad_network": [
        "Revcontent"
      ],
      "creative_first_seen": "2023-01-05T02:57:24Z",
      "creative_last_seen": "2023-01-06T16:29:02Z",
      "gravity": 1,
      "ad_strength": 6,
      "geo": [
        "CA"
      ],
      "devices": [
        "Desktop"
      ],
      "language": [
        "EN"
      ],
      "technology": [],
      "creative_image_name": "https://s3.amazonaws.com/resources.anstrex.com/thumbnails/revcontent_oilersnation_com_2023_01_05_f7e384e2.jpg?AWSAccessKeyId=ASIAYFCKTKJLBNYOXL7T&Signature=A8606ut2%2F2wS4xvKQ0d4R49cjTA%3D&x-amz-security-token=IQoJb3JpZ2luX2VjEBsaCXVzLWVhc3QtMSJHMEUCIQDIgBtf2mvRpUHZexQ%2BZ0H2gnyxMX%2F7gRvueAQGurqk7wIgM%2FpjZw7U1ueiB2C8jM%2BL5MIeooJvtclMv5LlZD30fLoq%2BAIIdBAAGgw1NjA2NDk2ODc2MzgiDD%2BS0k301DQC8pY2%2FyrVArnBzV1t7kbMteTLrA0ZtKSl1Oo2BbSTozZrBp02A31tqUj8%2FEDG2IRc%2BMQZq%2FABOfKo3gd35efXxFs9HoyuHqYjW7S02OYptDc1XRyL7FZgGNjo4Gd2KHeo%2F6FOiEkq3onCX9B4c8P%2F5UFtkDIddFSFiWLcGXR8OejgIJfUsuWfem%2BZY1XGLQ1NmcaGIwU1Z825EVRW7mBXAtjdcRAw8uv26teDADoaJIESsePsF7hCEXHlcWRWIO8%2F7jFUU2bHdpEa8B1y0ccO8Qz27304S7Yxablpr7FzJb8TjBFGW35xDJrTw%2FIiJ64rYBY%2Bsk2GiJ%2FCFDlSwRVWviIH9XmLh5%2BiAJXQ%2BRmVlr7RyOUKB0HwqXVOudqbRyx1s4s23YRVYCqgdHcJA5shORJyL%2F8RGNJgnKnzgjZV9hb%2FGu4%2BmffXfllVGw6ZkSwu9WRLiiewLbqdS0w%2FMNzX750GOp4Bzol9rohrSFxVCDJWEcQh3EbmmMN0xw%2FN3moiYhXivtwnu%2BuD9CaIv95eOOlFnWrrTP8RYdFVRvYJPaz0kUZkT%2BfUhleK1W5WY6VhBRv%2BdKBxmBslr%2F8Lgr8fje95TgbBhBDwT9B6y6s8GQnilQ6r6QywCQG4C%2BrAH91%2BpKZA0OuqP3y0fKlDasGIuonT9ZaaNcrq0Vn7HDuOWz0ykFg%3D&Expires=1673522797",
      "category": "Nutrition"
    },
    "1": {
      "creative_id": 3523172101,
      "creative_title": "Here's What Full Mouth Dental Implants Should Cost You in 2022",
      "translate_creative_title": "",
      "lp_domain": "dental-implant-guides.life",
      "ad_network": [
        "Revcontent"
      ],
      "creative_first_seen": "2023-01-04T04:52:06Z",
      "creative_last_seen": "2023-01-06T04:31:28Z",
      "gravity": 1,
      "ad_strength": 6,
      "geo": [
        "US"
      ],
      "devices": [
        "Mobile"
      ],
      "language": [
        "EN"
      ],
      "technology": [
        "SearchAdsArbitrage"
      ],
      "creative_image_name": "https://s3.amazonaws.com/resources.anstrex.com/thumbnails/revcontent_thehill_com_2023_01_04_0b55ab9e.jpg?AWSAccessKeyId=ASIAYFCKTKJLBNYOXL7T&Signature=Fg6KM9RMJySc6ccOgQRRYfYPwG0%3D&x-amz-security-token=IQoJb3JpZ2luX2VjEBsaCXVzLWVhc3QtMSJHMEUCIQDIgBtf2mvRpUHZexQ%2BZ0H2gnyxMX%2F7gRvueAQGurqk7wIgM%2FpjZw7U1ueiB2C8jM%2BL5MIeooJvtclMv5LlZD30fLoq%2BAIIdBAAGgw1NjA2NDk2ODc2MzgiDD%2BS0k301DQC8pY2%2FyrVArnBzV1t7kbMteTLrA0ZtKSl1Oo2BbSTozZrBp02A31tqUj8%2FEDG2IRc%2BMQZq%2FABOfKo3gd35efXxFs9HoyuHqYjW7S02OYptDc1XRyL7FZgGNjo4Gd2KHeo%2F6FOiEkq3onCX9B4c8P%2F5UFtkDIddFSFiWLcGXR8OejgIJfUsuWfem%2BZY1XGLQ1NmcaGIwU1Z825EVRW7mBXAtjdcRAw8uv26teDADoaJIESsePsF7hCEXHlcWRWIO8%2F7jFUU2bHdpEa8B1y0ccO8Qz27304S7Yxablpr7FzJb8TjBFGW35xDJrTw%2FIiJ64rYBY%2Bsk2GiJ%2FCFDlSwRVWviIH9XmLh5%2BiAJXQ%2BRmVlr7RyOUKB0HwqXVOudqbRyx1s4s23YRVYCqgdHcJA5shORJyL%2F8RGNJgnKnzgjZV9hb%2FGu4%2BmffXfllVGw6ZkSwu9WRLiiewLbqdS0w%2FMNzX750GOp4Bzol9rohrSFxVCDJWEcQh3EbmmMN0xw%2FN3moiYhXivtwnu%2BuD9CaIv95eOOlFnWrrTP8RYdFVRvYJPaz0kUZkT%2BfUhleK1W5WY6VhBRv%2BdKBxmBslr%2F8Lgr8fje95TgbBhBDwT9B6y6s8GQnilQ6r6QywCQG4C%2BrAH91%2BpKZA0OuqP3y0fKlDasGIuonT9ZaaNcrq0Vn7HDuOWz0ykFg%3D&Expires=1673522797",
      "aff_tracker": [
        "AdsBridge"
      ],
      "category": "Dentistry"
    },
    "2": {
      "creative_id": 3522141848,
      "creative_title": "63-year-old Woman with a Baby Face. Here's What She Does Before Bed",
      "translate_creative_title": "",
      "lp_domain": "health-infocenter.net",
      "ad_network": [
        "Revcontent"
      ],
      "creative_first_seen": "2022-12-30T15:48:05Z",
      "creative_last_seen": "2022-12-31T17:47:11Z",
      "gravity": 1,
      "ad_strength": 6,
      "geo": [
        "US"
      ],
      "devices": [
        "Mobile"
      ],
      "language": [
        "EN"
      ],
      "technology": [],
      "creative_image_name": "https://s3.amazonaws.com/resources.anstrex.com/thumbnails/revcontent_thehill_com_2022_12_30_8beb8511.png?AWSAccessKeyId=ASIAYFCKTKJLBNYOXL7T&Signature=5QntX7WuaSlSCmJHTT6ckYc%2FZZo%3D&x-amz-security-token=IQoJb3JpZ2luX2VjEBsaCXVzLWVhc3QtMSJHMEUCIQDIgBtf2mvRpUHZexQ%2BZ0H2gnyxMX%2F7gRvueAQGurqk7wIgM%2FpjZw7U1ueiB2C8jM%2BL5MIeooJvtclMv5LlZD30fLoq%2BAIIdBAAGgw1NjA2NDk2ODc2MzgiDD%2BS0k301DQC8pY2%2FyrVArnBzV1t7kbMteTLrA0ZtKSl1Oo2BbSTozZrBp02A31tqUj8%2FEDG2IRc%2BMQZq%2FABOfKo3gd35efXxFs9HoyuHqYjW7S02OYptDc1XRyL7FZgGNjo4Gd2KHeo%2F6FOiEkq3onCX9B4c8P%2F5UFtkDIddFSFiWLcGXR8OejgIJfUsuWfem%2BZY1XGLQ1NmcaGIwU1Z825EVRW7mBXAtjdcRAw8uv26teDADoaJIESsePsF7hCEXHlcWRWIO8%2F7jFUU2bHdpEa8B1y0ccO8Qz27304S7Yxablpr7FzJb8TjBFGW35xDJrTw%2FIiJ64rYBY%2Bsk2GiJ%2FCFDlSwRVWviIH9XmLh5%2BiAJXQ%2BRmVlr7RyOUKB0HwqXVOudqbRyx1s4s23YRVYCqgdHcJA5shORJyL%2F8RGNJgnKnzgjZV9hb%2FGu4%2BmffXfllVGw6ZkSwu9WRLiiewLbqdS0w%2FMNzX750GOp4Bzol9rohrSFxVCDJWEcQh3EbmmMN0xw%2FN3moiYhXivtwnu%2BuD9CaIv95eOOlFnWrrTP8RYdFVRvYJPaz0kUZkT%2BfUhleK1W5WY6VhBRv%2BdKBxmBslr%2F8Lgr8fje95TgbBhBDwT9B6y6s8GQnilQ6r6QywCQG4C%2BrAH91%2BpKZA0OuqP3y0fKlDasGIuonT9ZaaNcrq0Vn7HDuOWz0ykFg%3D&Expires=1673522797",
      "category": "Unknown"
    },
    "3": {
      "creative_id": 3522054756,
      "creative_title": "She Was a Star, Now She Works in Toronto",
      "translate_creative_title": "",
      "lp_domain": "yourdiy.com",
      "ad_network": [
        "Revcontent"
      ],
      "creative_first_seen": "2022-12-30T06:28:02Z",
      "creative_last_seen": "2022-12-31T12:28:34Z",
      "gravity": 1,
      "ad_strength": 6,
      "geo": [
        "CA"
      ],
      "devices": [
        "Desktop"
      ],
      "language": [
        "EN"
      ],
      "technology": [
        "WordPress",
        "AdsenseArbitrage"
      ],
      "creative_image_name": "https://s3.amazonaws.com/resources.anstrex.com/thumbnails/revcontent_breitbart_com_2022_12_30_f4809da5.jpg?AWSAccessKeyId=ASIAYFCKTKJLBNYOXL7T&Signature=c5KYqco047qYBWXQPPBTAcir62E%3D&x-amz-security-token=IQoJb3JpZ2luX2VjEBsaCXVzLWVhc3QtMSJHMEUCIQDIgBtf2mvRpUHZexQ%2BZ0H2gnyxMX%2F7gRvueAQGurqk7wIgM%2FpjZw7U1ueiB2C8jM%2BL5MIeooJvtclMv5LlZD30fLoq%2BAIIdBAAGgw1NjA2NDk2ODc2MzgiDD%2BS0k301DQC8pY2%2FyrVArnBzV1t7kbMteTLrA0ZtKSl1Oo2BbSTozZrBp02A31tqUj8%2FEDG2IRc%2BMQZq%2FABOfKo3gd35efXxFs9HoyuHqYjW7S02OYptDc1XRyL7FZgGNjo4Gd2KHeo%2F6FOiEkq3onCX9B4c8P%2F5UFtkDIddFSFiWLcGXR8OejgIJfUsuWfem%2BZY1XGLQ1NmcaGIwU1Z825EVRW7mBXAtjdcRAw8uv26teDADoaJIESsePsF7hCEXHlcWRWIO8%2F7jFUU2bHdpEa8B1y0ccO8Qz27304S7Yxablpr7FzJb8TjBFGW35xDJrTw%2FIiJ64rYBY%2Bsk2GiJ%2FCFDlSwRVWviIH9XmLh5%2BiAJXQ%2BRmVlr7RyOUKB0HwqXVOudqbRyx1s4s23YRVYCqgdHcJA5shORJyL%2F8RGNJgnKnzgjZV9hb%2FGu4%2BmffXfllVGw6ZkSwu9WRLiiewLbqdS0w%2FMNzX750GOp4Bzol9rohrSFxVCDJWEcQh3EbmmMN0xw%2FN3moiYhXivtwnu%2BuD9CaIv95eOOlFnWrrTP8RYdFVRvYJPaz0kUZkT%2BfUhleK1W5WY6VhBRv%2BdKBxmBslr%2F8Lgr8fje95TgbBhBDwT9B6y6s8GQnilQ6r6QywCQG4C%2BrAH91%2BpKZA0OuqP3y0fKlDasGIuonT9ZaaNcrq0Vn7HDuOWz0ykFg%3D&Expires=1673522797",
      "category": "Family"
    },
    "4": {
      "creative_id": 3520575765,
      "creative_title": "Buying One Isn't Illegal, but Your Provider Doesn't Want You to (Search Here)",
      "translate_creative_title": "",
      "lp_domain": "internet-us-2023.life",
      "ad_network": [
        "Revcontent"
      ],
      "creative_first_seen": "2022-12-23T22:56:42Z",
      "creative_last_seen": "2022-12-25T21:21:17Z",
      "gravity": 1,
      "ad_strength": 6,
      "geo": [
        "US"
      ],
      "devices": [
        "Desktop"
      ],
      "language": [
        "EN"
      ],
      "technology": [
        "SearchAdsArbitrage"
      ],
      "creative_image_name": "https://s3.amazonaws.com/resources.anstrex.com/thumbnails/revcontent_thehill_com_2022_12_23_71ac8ede.jpg?AWSAccessKeyId=ASIAYFCKTKJLBNYOXL7T&Signature=j%2BwAuxljsg6s8Fjb5ibQLoaTHZM%3D&x-amz-security-token=IQoJb3JpZ2luX2VjEBsaCXVzLWVhc3QtMSJHMEUCIQDIgBtf2mvRpUHZexQ%2BZ0H2gnyxMX%2F7gRvueAQGurqk7wIgM%2FpjZw7U1ueiB2C8jM%2BL5MIeooJvtclMv5LlZD30fLoq%2BAIIdBAAGgw1NjA2NDk2ODc2MzgiDD%2BS0k301DQC8pY2%2FyrVArnBzV1t7kbMteTLrA0ZtKSl1Oo2BbSTozZrBp02A31tqUj8%2FEDG2IRc%2BMQZq%2FABOfKo3gd35efXxFs9HoyuHqYjW7S02OYptDc1XRyL7FZgGNjo4Gd2KHeo%2F6FOiEkq3onCX9B4c8P%2F5UFtkDIddFSFiWLcGXR8OejgIJfUsuWfem%2BZY1XGLQ1NmcaGIwU1Z825EVRW7mBXAtjdcRAw8uv26teDADoaJIESsePsF7hCEXHlcWRWIO8%2F7jFUU2bHdpEa8B1y0ccO8Qz27304S7Yxablpr7FzJb8TjBFGW35xDJrTw%2FIiJ64rYBY%2Bsk2GiJ%2FCFDlSwRVWviIH9XmLh5%2BiAJXQ%2BRmVlr7RyOUKB0HwqXVOudqbRyx1s4s23YRVYCqgdHcJA5shORJyL%2F8RGNJgnKnzgjZV9hb%2FGu4%2BmffXfllVGw6ZkSwu9WRLiiewLbqdS0w%2FMNzX750GOp4Bzol9rohrSFxVCDJWEcQh3EbmmMN0xw%2FN3moiYhXivtwnu%2BuD9CaIv95eOOlFnWrrTP8RYdFVRvYJPaz0kUZkT%2BfUhleK1W5WY6VhBRv%2BdKBxmBslr%2F8Lgr8fje95TgbBhBDwT9B6y6s8GQnilQ6r6QywCQG4C%2BrAH91%2BpKZA0OuqP3y0fKlDasGIuonT9ZaaNcrq0Vn7HDuOWz0ykFg%3D&Expires=1673522797",
      "aff_tracker": [
        "AdsBridge"
      ],
      "category": "Unknown"
    },
    "5": {
      "creative_id": 3520451429,
      "creative_title": "Hair Transplant in the USA Can Be Cheaper Than You Think (Check Here!)",
      "translate_creative_title": "",
      "lp_domain": "hair-transplant-in-us.site",
      "ad_network": [
        "Revcontent"
      ],
      "creative_first_seen": "2022-12-23T09:39:52Z",
      "creative_last_seen": "2022-12-24T14:23:15Z",
      "gravity": 1,
      "ad_strength": 6,
      "geo": [
        "GB"
      ],
      "devices": [
        "Desktop"
      ],
      "language": [
        "EN"
      ],
      "technology": [],
      "creative_image_name": "https://s3.amazonaws.com/resources.anstrex.com/thumbnails/revcontent_breitbart_com_2022_12_23_51ee6a7d.jpg?AWSAccessKeyId=ASIAYFCKTKJLBNYOXL7T&Signature=2AxpPBCuPG5zt1Ass8Lg%2BBou5Oo%3D&x-amz-security-token=IQoJb3JpZ2luX2VjEBsaCXVzLWVhc3QtMSJHMEUCIQDIgBtf2mvRpUHZexQ%2BZ0H2gnyxMX%2F7gRvueAQGurqk7wIgM%2FpjZw7U1ueiB2C8jM%2BL5MIeooJvtclMv5LlZD30fLoq%2BAIIdBAAGgw1NjA2NDk2ODc2MzgiDD%2BS0k301DQC8pY2%2FyrVArnBzV1t7kbMteTLrA0ZtKSl1Oo2BbSTozZrBp02A31tqUj8%2FEDG2IRc%2BMQZq%2FABOfKo3gd35efXxFs9HoyuHqYjW7S02OYptDc1XRyL7FZgGNjo4Gd2KHeo%2F6FOiEkq3onCX9B4c8P%2F5UFtkDIddFSFiWLcGXR8OejgIJfUsuWfem%2BZY1XGLQ1NmcaGIwU1Z825EVRW7mBXAtjdcRAw8uv26teDADoaJIESsePsF7hCEXHlcWRWIO8%2F7jFUU2bHdpEa8B1y0ccO8Qz27304S7Yxablpr7FzJb8TjBFGW35xDJrTw%2FIiJ64rYBY%2Bsk2GiJ%2FCFDlSwRVWviIH9XmLh5%2BiAJXQ%2BRmVlr7RyOUKB0HwqXVOudqbRyx1s4s23YRVYCqgdHcJA5shORJyL%2F8RGNJgnKnzgjZV9hb%2FGu4%2BmffXfllVGw6ZkSwu9WRLiiewLbqdS0w%2FMNzX750GOp4Bzol9rohrSFxVCDJWEcQh3EbmmMN0xw%2FN3moiYhXivtwnu%2BuD9CaIv95eOOlFnWrrTP8RYdFVRvYJPaz0kUZkT%2BfUhleK1W5WY6VhBRv%2BdKBxmBslr%2F8Lgr8fje95TgbBhBDwT9B6y6s8GQnilQ6r6QywCQG4C%2BrAH91%2BpKZA0OuqP3y0fKlDasGIuonT9ZaaNcrq0Vn7HDuOWz0ykFg%3D&Expires=1673522797",
      "aff_tracker": [
        "Binom"
      ],
      "category": "Unknown"
    },
    "6": {
      "creative_id": 3520332114,
      "creative_title": "Get a Hair Transplant Done in the USA (See Options)",
      "translate_creative_title": "",
      "lp_domain": "hair-transplant-in-us.site",
      "ad_network": [
        "Revcontent"
      ],
      "creative_first_seen": "2022-12-22T21:53:02Z",
      "creative_last_seen": "2022-12-24T00:36:57Z",
      "gravity": 1,
      "ad_strength": 6,
      "geo": [
        "ZA"
      ],
      "devices": [
        "Desktop"
      ],
      "language": [
        "EN"
      ],
      "technology": [],
      "creative_image_name": "https://s3.amazonaws.com/resources.anstrex.com/thumbnails/revcontent_waynedupree_com_2022_12_22_9a283dd2.jpg?AWSAccessKeyId=ASIAYFCKTKJLBNYOXL7T&Signature=6MBJv%2FHk6pyMvv6nTt56f2lr9jk%3D&x-amz-security-token=IQoJb3JpZ2luX2VjEBsaCXVzLWVhc3QtMSJHMEUCIQDIgBtf2mvRpUHZexQ%2BZ0H2gnyxMX%2F7gRvueAQGurqk7wIgM%2FpjZw7U1ueiB2C8jM%2BL5MIeooJvtclMv5LlZD30fLoq%2BAIIdBAAGgw1NjA2NDk2ODc2MzgiDD%2BS0k301DQC8pY2%2FyrVArnBzV1t7kbMteTLrA0ZtKSl1Oo2BbSTozZrBp02A31tqUj8%2FEDG2IRc%2BMQZq%2FABOfKo3gd35efXxFs9HoyuHqYjW7S02OYptDc1XRyL7FZgGNjo4Gd2KHeo%2F6FOiEkq3onCX9B4c8P%2F5UFtkDIddFSFiWLcGXR8OejgIJfUsuWfem%2BZY1XGLQ1NmcaGIwU1Z825EVRW7mBXAtjdcRAw8uv26teDADoaJIESsePsF7hCEXHlcWRWIO8%2F7jFUU2bHdpEa8B1y0ccO8Qz27304S7Yxablpr7FzJb8TjBFGW35xDJrTw%2FIiJ64rYBY%2Bsk2GiJ%2FCFDlSwRVWviIH9XmLh5%2BiAJXQ%2BRmVlr7RyOUKB0HwqXVOudqbRyx1s4s23YRVYCqgdHcJA5shORJyL%2F8RGNJgnKnzgjZV9hb%2FGu4%2BmffXfllVGw6ZkSwu9WRLiiewLbqdS0w%2FMNzX750GOp4Bzol9rohrSFxVCDJWEcQh3EbmmMN0xw%2FN3moiYhXivtwnu%2BuD9CaIv95eOOlFnWrrTP8RYdFVRvYJPaz0kUZkT%2BfUhleK1W5WY6VhBRv%2BdKBxmBslr%2F8Lgr8fje95TgbBhBDwT9B6y6s8GQnilQ6r6QywCQG4C%2BrAH91%2BpKZA0OuqP3y0fKlDasGIuonT9ZaaNcrq0Vn7HDuOWz0ykFg%3D&Expires=1673522797",
      "aff_tracker": [
        "Binom"
      ],
      "category": "Unknown"
    },
    "7": {
      "creative_id": 3520202146,
      "creative_title": "Get a Hair Transplant Done in the USA (See Options)",
      "translate_creative_title": "",
      "lp_domain": "hair-transplant-in-us.site",
      "ad_network": [
        "Revcontent"
      ],
      "creative_first_seen": "2022-12-22T08:42:49Z",
      "creative_last_seen": "2022-12-24T03:52:12Z",
      "gravity": 1,
      "ad_strength": 6,
      "geo": [
        "ZA"
      ],
      "devices": [
        "Desktop"
      ],
      "language": [
        "EN"
      ],
      "technology": [],
      "creative_image_name": "https://s3.amazonaws.com/resources.anstrex.com/thumbnails/revcontent_metatube_com_2022_12_22_8501f3f0.jpg?AWSAccessKeyId=ASIAYFCKTKJLBNYOXL7T&Signature=0N1gSKEF8s7X4NQmaYs0pzbGkpo%3D&x-amz-security-token=IQoJb3JpZ2luX2VjEBsaCXVzLWVhc3QtMSJHMEUCIQDIgBtf2mvRpUHZexQ%2BZ0H2gnyxMX%2F7gRvueAQGurqk7wIgM%2FpjZw7U1ueiB2C8jM%2BL5MIeooJvtclMv5LlZD30fLoq%2BAIIdBAAGgw1NjA2NDk2ODc2MzgiDD%2BS0k301DQC8pY2%2FyrVArnBzV1t7kbMteTLrA0ZtKSl1Oo2BbSTozZrBp02A31tqUj8%2FEDG2IRc%2BMQZq%2FABOfKo3gd35efXxFs9HoyuHqYjW7S02OYptDc1XRyL7FZgGNjo4Gd2KHeo%2F6FOiEkq3onCX9B4c8P%2F5UFtkDIddFSFiWLcGXR8OejgIJfUsuWfem%2BZY1XGLQ1NmcaGIwU1Z825EVRW7mBXAtjdcRAw8uv26teDADoaJIESsePsF7hCEXHlcWRWIO8%2F7jFUU2bHdpEa8B1y0ccO8Qz27304S7Yxablpr7FzJb8TjBFGW35xDJrTw%2FIiJ64rYBY%2Bsk2GiJ%2FCFDlSwRVWviIH9XmLh5%2BiAJXQ%2BRmVlr7RyOUKB0HwqXVOudqbRyx1s4s23YRVYCqgdHcJA5shORJyL%2F8RGNJgnKnzgjZV9hb%2FGu4%2BmffXfllVGw6ZkSwu9WRLiiewLbqdS0w%2FMNzX750GOp4Bzol9rohrSFxVCDJWEcQh3EbmmMN0xw%2FN3moiYhXivtwnu%2BuD9CaIv95eOOlFnWrrTP8RYdFVRvYJPaz0kUZkT%2BfUhleK1W5WY6VhBRv%2BdKBxmBslr%2F8Lgr8fje95TgbBhBDwT9B6y6s8GQnilQ6r6QywCQG4C%2BrAH91%2BpKZA0OuqP3y0fKlDasGIuonT9ZaaNcrq0Vn7HDuOWz0ykFg%3D&Expires=1673522797",
      "aff_tracker": [
        "Binom"
      ],
      "category": "Unknown"
    },
    "8": {
      "creative_id": 3518869132,
      "creative_title": "Γιατί η καούρα χειροτερεύει όσο μεγαλώνουμε;",
      "translate_creative_title": "Why does the heartburn get worse as we grow older? <PPPP> ACUST OIL MAX\n",
      "lp_domain": "healthmag.gr",
      "ad_network": [
        "EngageYa"
      ],
      "creative_first_seen": "2022-12-16T15:25:43Z",
      "creative_last_seen": "2022-12-17T15:47:02Z",
      "gravity": 1,
      "ad_strength": 6,
      "geo": [
        "GR"
      ],
      "devices": [
        "Desktop",
        "Mobile"
      ],
      "language": [
        "EL"
      ],
      "technology": [
        "WordPress",
        "AdsenseArbitrage"
      ],
      "creative_image_name": "https://s3.amazonaws.com/resources.anstrex.com/thumbnails/engageya_com_economico_gr_2022_12_16_28c48ed4.jpg?AWSAccessKeyId=ASIAYFCKTKJLBNYOXL7T&Signature=bq6%2FsdpbO43cYYaS1RTEpoWMoZY%3D&x-amz-security-token=IQoJb3JpZ2luX2VjEBsaCXVzLWVhc3QtMSJHMEUCIQDIgBtf2mvRpUHZexQ%2BZ0H2gnyxMX%2F7gRvueAQGurqk7wIgM%2FpjZw7U1ueiB2C8jM%2BL5MIeooJvtclMv5LlZD30fLoq%2BAIIdBAAGgw1NjA2NDk2ODc2MzgiDD%2BS0k301DQC8pY2%2FyrVArnBzV1t7kbMteTLrA0ZtKSl1Oo2BbSTozZrBp02A31tqUj8%2FEDG2IRc%2BMQZq%2FABOfKo3gd35efXxFs9HoyuHqYjW7S02OYptDc1XRyL7FZgGNjo4Gd2KHeo%2F6FOiEkq3onCX9B4c8P%2F5UFtkDIddFSFiWLcGXR8OejgIJfUsuWfem%2BZY1XGLQ1NmcaGIwU1Z825EVRW7mBXAtjdcRAw8uv26teDADoaJIESsePsF7hCEXHlcWRWIO8%2F7jFUU2bHdpEa8B1y0ccO8Qz27304S7Yxablpr7FzJb8TjBFGW35xDJrTw%2FIiJ64rYBY%2Bsk2GiJ%2FCFDlSwRVWviIH9XmLh5%2BiAJXQ%2BRmVlr7RyOUKB0HwqXVOudqbRyx1s4s23YRVYCqgdHcJA5shORJyL%2F8RGNJgnKnzgjZV9hb%2FGu4%2BmffXfllVGw6ZkSwu9WRLiiewLbqdS0w%2FMNzX750GOp4Bzol9rohrSFxVCDJWEcQh3EbmmMN0xw%2FN3moiYhXivtwnu%2BuD9CaIv95eOOlFnWrrTP8RYdFVRvYJPaz0kUZkT%2BfUhleK1W5WY6VhBRv%2BdKBxmBslr%2F8Lgr8fje95TgbBhBDwT9B6y6s8GQnilQ6r6QywCQG4C%2BrAH91%2BpKZA0OuqP3y0fKlDasGIuonT9ZaaNcrq0Vn7HDuOWz0ykFg%3D&Expires=1673522797",
      "category": "Boating"
    },
    "9": {
      "creative_id": 3518363460,
      "creative_title": "Doe dit voordat je naar bed gaat, en je broek past de derde dag niet!",
      "translate_creative_title": "Do this before you go to bed, and your pants don't fit the third day!",
      "lp_domain": "rundumgesund.de",
      "ad_network": [
        "Revcontent"
      ],
      "creative_first_seen": "2022-12-14T11:10:12Z",
      "creative_last_seen": "2022-12-15T13:06:07Z",
      "gravity": 1,
      "ad_strength": 6,
      "geo": [
        "BE"
      ],
      "devices": [
        "Desktop"
      ],
      "language": [
        "NL"
      ],
      "technology": [
        "WordPress",
        "AdsenseArbitrage"
      ],
      "creative_image_name": "https://s3.amazonaws.com/resources.anstrex.com/thumbnails/revcontent_thebiglead_com_2022_12_14_99331b0a.jpg?AWSAccessKeyId=ASIAYFCKTKJLBNYOXL7T&Signature=2txhwIz2UJ78QDj2jwyDWKd2yXg%3D&x-amz-security-token=IQoJb3JpZ2luX2VjEBsaCXVzLWVhc3QtMSJHMEUCIQDIgBtf2mvRpUHZexQ%2BZ0H2gnyxMX%2F7gRvueAQGurqk7wIgM%2FpjZw7U1ueiB2C8jM%2BL5MIeooJvtclMv5LlZD30fLoq%2BAIIdBAAGgw1NjA2NDk2ODc2MzgiDD%2BS0k301DQC8pY2%2FyrVArnBzV1t7kbMteTLrA0ZtKSl1Oo2BbSTozZrBp02A31tqUj8%2FEDG2IRc%2BMQZq%2FABOfKo3gd35efXxFs9HoyuHqYjW7S02OYptDc1XRyL7FZgGNjo4Gd2KHeo%2F6FOiEkq3onCX9B4c8P%2F5UFtkDIddFSFiWLcGXR8OejgIJfUsuWfem%2BZY1XGLQ1NmcaGIwU1Z825EVRW7mBXAtjdcRAw8uv26teDADoaJIESsePsF7hCEXHlcWRWIO8%2F7jFUU2bHdpEa8B1y0ccO8Qz27304S7Yxablpr7FzJb8TjBFGW35xDJrTw%2FIiJ64rYBY%2Bsk2GiJ%2FCFDlSwRVWviIH9XmLh5%2BiAJXQ%2BRmVlr7RyOUKB0HwqXVOudqbRyx1s4s23YRVYCqgdHcJA5shORJyL%2F8RGNJgnKnzgjZV9hb%2FGu4%2BmffXfllVGw6ZkSwu9WRLiiewLbqdS0w%2FMNzX750GOp4Bzol9rohrSFxVCDJWEcQh3EbmmMN0xw%2FN3moiYhXivtwnu%2BuD9CaIv95eOOlFnWrrTP8RYdFVRvYJPaz0kUZkT%2BfUhleK1W5WY6VhBRv%2BdKBxmBslr%2F8Lgr8fje95TgbBhBDwT9B6y6s8GQnilQ6r6QywCQG4C%2BrAH91%2BpKZA0OuqP3y0fKlDasGIuonT9ZaaNcrq0Vn7HDuOWz0ykFg%3D&Expires=1673522798",
      "category": "Environment"
    },
    "10": {
      "creative_id": 3518350632,
      "creative_title": "Professora De Matemática Larga O Emprego Com R$ 4.180.505 Na Sua Conta",
      "translate_creative_title": "Mathematics teacher drops job with $ 4,180,505 in your account",
      "lp_domain": "oli22.store",
      "ad_network": [
        "Revcontent"
      ],
      "creative_first_seen": "2022-12-14T09:43:46Z",
      "creative_last_seen": "2022-12-16T05:55:58Z",
      "gravity": 1,
      "ad_strength": 6,
      "geo": [
        "BR"
      ],
      "devices": [
        "Desktop"
      ],
      "language": [
        "PT"
      ],
      "technology": [],
      "creative_image_name": "https://s3.amazonaws.com/resources.anstrex.com/thumbnails/revcontent_kltv_com_2022_12_14_8cc0745e.jpg?AWSAccessKeyId=ASIAYFCKTKJLBNYOXL7T&Signature=%2FUz%2B6vcaMvzBlneXO7WRgA%2B0tVE%3D&x-amz-security-token=IQoJb3JpZ2luX2VjEBsaCXVzLWVhc3QtMSJHMEUCIQDIgBtf2mvRpUHZexQ%2BZ0H2gnyxMX%2F7gRvueAQGurqk7wIgM%2FpjZw7U1ueiB2C8jM%2BL5MIeooJvtclMv5LlZD30fLoq%2BAIIdBAAGgw1NjA2NDk2ODc2MzgiDD%2BS0k301DQC8pY2%2FyrVArnBzV1t7kbMteTLrA0ZtKSl1Oo2BbSTozZrBp02A31tqUj8%2FEDG2IRc%2BMQZq%2FABOfKo3gd35efXxFs9HoyuHqYjW7S02OYptDc1XRyL7FZgGNjo4Gd2KHeo%2F6FOiEkq3onCX9B4c8P%2F5UFtkDIddFSFiWLcGXR8OejgIJfUsuWfem%2BZY1XGLQ1NmcaGIwU1Z825EVRW7mBXAtjdcRAw8uv26teDADoaJIESsePsF7hCEXHlcWRWIO8%2F7jFUU2bHdpEa8B1y0ccO8Qz27304S7Yxablpr7FzJb8TjBFGW35xDJrTw%2FIiJ64rYBY%2Bsk2GiJ%2FCFDlSwRVWviIH9XmLh5%2BiAJXQ%2BRmVlr7RyOUKB0HwqXVOudqbRyx1s4s23YRVYCqgdHcJA5shORJyL%2F8RGNJgnKnzgjZV9hb%2FGu4%2BmffXfllVGw6ZkSwu9WRLiiewLbqdS0w%2FMNzX750GOp4Bzol9rohrSFxVCDJWEcQh3EbmmMN0xw%2FN3moiYhXivtwnu%2BuD9CaIv95eOOlFnWrrTP8RYdFVRvYJPaz0kUZkT%2BfUhleK1W5WY6VhBRv%2BdKBxmBslr%2F8Lgr8fje95TgbBhBDwT9B6y6s8GQnilQ6r6QywCQG4C%2BrAH91%2BpKZA0OuqP3y0fKlDasGIuonT9ZaaNcrq0Vn7HDuOWz0ykFg%3D&Expires=1673522798",
      "aff_tracker": [
        "PeerClick"
      ],
      "category": "Unknown"
    },
    "11": {
      "creative_id": 3518098922,
      "creative_title": "30 Actors and Their Stunt Doubles Side by Side",
      "translate_creative_title": "",
      "lp_domain": "definition.org",
      "ad_network": [
        "Revcontent"
      ],
      "creative_first_seen": "2022-12-13T07:54:50Z",
      "creative_last_seen": "2022-12-14T23:59:09Z",
      "gravity": 1,
      "ad_strength": 6,
      "geo": [
        "AU"
      ],
      "devices": [
        "Mobile"
      ],
      "language": [
        "EN"
      ],
      "technology": [
        "WordPress",
        "AdsenseArbitrage"
      ],
      "creative_image_name": "https://s3.amazonaws.com/resources.anstrex.com/thumbnails/revcontent_newsmax_com_2022_12_13_5d659b26.png?AWSAccessKeyId=ASIAYFCKTKJLBNYOXL7T&Signature=1fJsLdx7KH47epsf1Wc5ypA5j%2Bw%3D&x-amz-security-token=IQoJb3JpZ2luX2VjEBsaCXVzLWVhc3QtMSJHMEUCIQDIgBtf2mvRpUHZexQ%2BZ0H2gnyxMX%2F7gRvueAQGurqk7wIgM%2FpjZw7U1ueiB2C8jM%2BL5MIeooJvtclMv5LlZD30fLoq%2BAIIdBAAGgw1NjA2NDk2ODc2MzgiDD%2BS0k301DQC8pY2%2FyrVArnBzV1t7kbMteTLrA0ZtKSl1Oo2BbSTozZrBp02A31tqUj8%2FEDG2IRc%2BMQZq%2FABOfKo3gd35efXxFs9HoyuHqYjW7S02OYptDc1XRyL7FZgGNjo4Gd2KHeo%2F6FOiEkq3onCX9B4c8P%2F5UFtkDIddFSFiWLcGXR8OejgIJfUsuWfem%2BZY1XGLQ1NmcaGIwU1Z825EVRW7mBXAtjdcRAw8uv26teDADoaJIESsePsF7hCEXHlcWRWIO8%2F7jFUU2bHdpEa8B1y0ccO8Qz27304S7Yxablpr7FzJb8TjBFGW35xDJrTw%2FIiJ64rYBY%2Bsk2GiJ%2FCFDlSwRVWviIH9XmLh5%2BiAJXQ%2BRmVlr7RyOUKB0HwqXVOudqbRyx1s4s23YRVYCqgdHcJA5shORJyL%2F8RGNJgnKnzgjZV9hb%2FGu4%2BmffXfllVGw6ZkSwu9WRLiiewLbqdS0w%2FMNzX750GOp4Bzol9rohrSFxVCDJWEcQh3EbmmMN0xw%2FN3moiYhXivtwnu%2BuD9CaIv95eOOlFnWrrTP8RYdFVRvYJPaz0kUZkT%2BfUhleK1W5WY6VhBRv%2BdKBxmBslr%2F8Lgr8fje95TgbBhBDwT9B6y6s8GQnilQ6r6QywCQG4C%2BrAH91%2BpKZA0OuqP3y0fKlDasGIuonT9ZaaNcrq0Vn7HDuOWz0ykFg%3D&Expires=1673522798",
      "category": "Education"
    },
    "12": {
      "creative_id": 3518048197,
      "creative_title": "Seeing Double - 10 Celebrities You Didn't Know Were Twins",
      "translate_creative_title": "",
      "lp_domain": "itsthevibe.com",
      "ad_network": [
        "Revcontent"
      ],
      "creative_first_seen": "2022-12-13T02:23:56Z",
      "creative_last_seen": "2022-12-14T08:02:40Z",
      "gravity": 1,
      "ad_strength": 6,
      "geo": [
        "AU"
      ],
      "devices": [
        "Mobile"
      ],
      "language": [
        "EN"
      ],
      "technology": [
        "WordPress",
        "AdsenseArbitrage"
      ],
      "creative_image_name": "https://s3.amazonaws.com/resources.anstrex.com/thumbnails/revcontent_sportingnews_com_2022_12_13_908cf8b4.jpg?AWSAccessKeyId=ASIAYFCKTKJLBNYOXL7T&Signature=IIZmin%2FrkePPj4sjbahB40WD7I0%3D&x-amz-security-token=IQoJb3JpZ2luX2VjEBsaCXVzLWVhc3QtMSJHMEUCIQDIgBtf2mvRpUHZexQ%2BZ0H2gnyxMX%2F7gRvueAQGurqk7wIgM%2FpjZw7U1ueiB2C8jM%2BL5MIeooJvtclMv5LlZD30fLoq%2BAIIdBAAGgw1NjA2NDk2ODc2MzgiDD%2BS0k301DQC8pY2%2FyrVArnBzV1t7kbMteTLrA0ZtKSl1Oo2BbSTozZrBp02A31tqUj8%2FEDG2IRc%2BMQZq%2FABOfKo3gd35efXxFs9HoyuHqYjW7S02OYptDc1XRyL7FZgGNjo4Gd2KHeo%2F6FOiEkq3onCX9B4c8P%2F5UFtkDIddFSFiWLcGXR8OejgIJfUsuWfem%2BZY1XGLQ1NmcaGIwU1Z825EVRW7mBXAtjdcRAw8uv26teDADoaJIESsePsF7hCEXHlcWRWIO8%2F7jFUU2bHdpEa8B1y0ccO8Qz27304S7Yxablpr7FzJb8TjBFGW35xDJrTw%2FIiJ64rYBY%2Bsk2GiJ%2FCFDlSwRVWviIH9XmLh5%2BiAJXQ%2BRmVlr7RyOUKB0HwqXVOudqbRyx1s4s23YRVYCqgdHcJA5shORJyL%2F8RGNJgnKnzgjZV9hb%2FGu4%2BmffXfllVGw6ZkSwu9WRLiiewLbqdS0w%2FMNzX750GOp4Bzol9rohrSFxVCDJWEcQh3EbmmMN0xw%2FN3moiYhXivtwnu%2BuD9CaIv95eOOlFnWrrTP8RYdFVRvYJPaz0kUZkT%2BfUhleK1W5WY6VhBRv%2BdKBxmBslr%2F8Lgr8fje95TgbBhBDwT9B6y6s8GQnilQ6r6QywCQG4C%2BrAH91%2BpKZA0OuqP3y0fKlDasGIuonT9ZaaNcrq0Vn7HDuOWz0ykFg%3D&Expires=1673522798",
      "category": "Music"
    },
    "13": {
      "creative_id": 3517557254,
      "creative_title": "Perfect for a Charming Escape in These Best Small Towns in Us",
      "translate_creative_title": "",
      "lp_domain": "definition.org",
      "ad_network": [
        "Revcontent"
      ],
      "creative_first_seen": "2022-12-11T01:13:47Z",
      "creative_last_seen": "2022-12-12T13:34:47Z",
      "gravity": 1,
      "ad_strength": 6,
      "geo": [
        "AU"
      ],
      "devices": [
        "Desktop"
      ],
      "language": [
        "EN"
      ],
      "technology": [
        "WordPress",
        "AdsenseArbitrage"
      ],
      "creative_image_name": "https://s3.amazonaws.com/resources.anstrex.com/thumbnails/revcontent_nbc4i_com_2022_12_11_9f6851c4.jpg?AWSAccessKeyId=ASIAYFCKTKJLBNYOXL7T&Signature=VFRjc%2BTfFaW7DbSh1ESSWl5Ksts%3D&x-amz-security-token=IQoJb3JpZ2luX2VjEBsaCXVzLWVhc3QtMSJHMEUCIQDIgBtf2mvRpUHZexQ%2BZ0H2gnyxMX%2F7gRvueAQGurqk7wIgM%2FpjZw7U1ueiB2C8jM%2BL5MIeooJvtclMv5LlZD30fLoq%2BAIIdBAAGgw1NjA2NDk2ODc2MzgiDD%2BS0k301DQC8pY2%2FyrVArnBzV1t7kbMteTLrA0ZtKSl1Oo2BbSTozZrBp02A31tqUj8%2FEDG2IRc%2BMQZq%2FABOfKo3gd35efXxFs9HoyuHqYjW7S02OYptDc1XRyL7FZgGNjo4Gd2KHeo%2F6FOiEkq3onCX9B4c8P%2F5UFtkDIddFSFiWLcGXR8OejgIJfUsuWfem%2BZY1XGLQ1NmcaGIwU1Z825EVRW7mBXAtjdcRAw8uv26teDADoaJIESsePsF7hCEXHlcWRWIO8%2F7jFUU2bHdpEa8B1y0ccO8Qz27304S7Yxablpr7FzJb8TjBFGW35xDJrTw%2FIiJ64rYBY%2Bsk2GiJ%2FCFDlSwRVWviIH9XmLh5%2BiAJXQ%2BRmVlr7RyOUKB0HwqXVOudqbRyx1s4s23YRVYCqgdHcJA5shORJyL%2F8RGNJgnKnzgjZV9hb%2FGu4%2BmffXfllVGw6ZkSwu9WRLiiewLbqdS0w%2FMNzX750GOp4Bzol9rohrSFxVCDJWEcQh3EbmmMN0xw%2FN3moiYhXivtwnu%2BuD9CaIv95eOOlFnWrrTP8RYdFVRvYJPaz0kUZkT%2BfUhleK1W5WY6VhBRv%2BdKBxmBslr%2F8Lgr8fje95TgbBhBDwT9B6y6s8GQnilQ6r6QywCQG4C%2BrAH91%2BpKZA0OuqP3y0fKlDasGIuonT9ZaaNcrq0Vn7HDuOWz0ykFg%3D&Expires=1673522798",
      "category": "Education"
    },
    "14": {
      "creative_id": 3517373212,
      "creative_title": "Kadınlar Eflatun Bankacılık’la Mutlu",
      "translate_creative_title": "Women HAPPY WITH EFLATUN BANKING <PPPP> Albaraka Türk\n",
      "lp_domain": "albaraka.com.tr",
      "ad_network": [
        "EngageYa"
      ],
      "creative_first_seen": "2022-12-10T07:02:28Z",
      "creative_last_seen": "2022-12-11T19:44:00Z",
      "gravity": 1,
      "ad_strength": 6,
      "geo": [
        "TR"
      ],
      "devices": [
        "Desktop",
        "Mobile"
      ],
      "language": [
        "TR"
      ],
      "technology": [],
      "creative_image_name": "https://s3.amazonaws.com/resources.anstrex.com/thumbnails/engageya_com_haber7_com_2022_12_10_62bf035f.jpg?AWSAccessKeyId=ASIAYFCKTKJLBNYOXL7T&Signature=lJe5UV4Dk9qmJxsClb3pxoywiNw%3D&x-amz-security-token=IQoJb3JpZ2luX2VjEBsaCXVzLWVhc3QtMSJHMEUCIQDIgBtf2mvRpUHZexQ%2BZ0H2gnyxMX%2F7gRvueAQGurqk7wIgM%2FpjZw7U1ueiB2C8jM%2BL5MIeooJvtclMv5LlZD30fLoq%2BAIIdBAAGgw1NjA2NDk2ODc2MzgiDD%2BS0k301DQC8pY2%2FyrVArnBzV1t7kbMteTLrA0ZtKSl1Oo2BbSTozZrBp02A31tqUj8%2FEDG2IRc%2BMQZq%2FABOfKo3gd35efXxFs9HoyuHqYjW7S02OYptDc1XRyL7FZgGNjo4Gd2KHeo%2F6FOiEkq3onCX9B4c8P%2F5UFtkDIddFSFiWLcGXR8OejgIJfUsuWfem%2BZY1XGLQ1NmcaGIwU1Z825EVRW7mBXAtjdcRAw8uv26teDADoaJIESsePsF7hCEXHlcWRWIO8%2F7jFUU2bHdpEa8B1y0ccO8Qz27304S7Yxablpr7FzJb8TjBFGW35xDJrTw%2FIiJ64rYBY%2Bsk2GiJ%2FCFDlSwRVWviIH9XmLh5%2BiAJXQ%2BRmVlr7RyOUKB0HwqXVOudqbRyx1s4s23YRVYCqgdHcJA5shORJyL%2F8RGNJgnKnzgjZV9hb%2FGu4%2BmffXfllVGw6ZkSwu9WRLiiewLbqdS0w%2FMNzX750GOp4Bzol9rohrSFxVCDJWEcQh3EbmmMN0xw%2FN3moiYhXivtwnu%2BuD9CaIv95eOOlFnWrrTP8RYdFVRvYJPaz0kUZkT%2BfUhleK1W5WY6VhBRv%2BdKBxmBslr%2F8Lgr8fje95TgbBhBDwT9B6y6s8GQnilQ6r6QywCQG4C%2BrAH91%2BpKZA0OuqP3y0fKlDasGIuonT9ZaaNcrq0Vn7HDuOWz0ykFg%3D&Expires=1673522798",
      "category": "Religion and Spirituality"
    },
    "15": {
      "creative_id": 3517338281,
      "creative_title": "New Initiative Will Cover the Cost to Install Solar if You Live in These Zips",
      "translate_creative_title": "",
      "lp_domain": "everyday-finance.com",
      "ad_network": [
        "Revcontent"
      ],
      "creative_first_seen": "2022-12-10T03:08:16Z",
      "creative_last_seen": "2022-12-11T20:36:34Z",
      "gravity": 1,
      "ad_strength": 6,
      "geo": [
        "US"
      ],
      "devices": [
        "Mobile"
      ],
      "language": [
        "EN"
      ],
      "technology": [],
      "creative_image_name": "https://s3.amazonaws.com/resources.anstrex.com/thumbnails/revcontent_wnd_com_2022_12_10_3db490ad.jpg?AWSAccessKeyId=ASIAYFCKTKJLBNYOXL7T&Signature=qF4drFKlttpOEKgkg8IC8WTbzuY%3D&x-amz-security-token=IQoJb3JpZ2luX2VjEBsaCXVzLWVhc3QtMSJHMEUCIQDIgBtf2mvRpUHZexQ%2BZ0H2gnyxMX%2F7gRvueAQGurqk7wIgM%2FpjZw7U1ueiB2C8jM%2BL5MIeooJvtclMv5LlZD30fLoq%2BAIIdBAAGgw1NjA2NDk2ODc2MzgiDD%2BS0k301DQC8pY2%2FyrVArnBzV1t7kbMteTLrA0ZtKSl1Oo2BbSTozZrBp02A31tqUj8%2FEDG2IRc%2BMQZq%2FABOfKo3gd35efXxFs9HoyuHqYjW7S02OYptDc1XRyL7FZgGNjo4Gd2KHeo%2F6FOiEkq3onCX9B4c8P%2F5UFtkDIddFSFiWLcGXR8OejgIJfUsuWfem%2BZY1XGLQ1NmcaGIwU1Z825EVRW7mBXAtjdcRAw8uv26teDADoaJIESsePsF7hCEXHlcWRWIO8%2F7jFUU2bHdpEa8B1y0ccO8Qz27304S7Yxablpr7FzJb8TjBFGW35xDJrTw%2FIiJ64rYBY%2Bsk2GiJ%2FCFDlSwRVWviIH9XmLh5%2BiAJXQ%2BRmVlr7RyOUKB0HwqXVOudqbRyx1s4s23YRVYCqgdHcJA5shORJyL%2F8RGNJgnKnzgjZV9hb%2FGu4%2BmffXfllVGw6ZkSwu9WRLiiewLbqdS0w%2FMNzX750GOp4Bzol9rohrSFxVCDJWEcQh3EbmmMN0xw%2FN3moiYhXivtwnu%2BuD9CaIv95eOOlFnWrrTP8RYdFVRvYJPaz0kUZkT%2BfUhleK1W5WY6VhBRv%2BdKBxmBslr%2F8Lgr8fje95TgbBhBDwT9B6y6s8GQnilQ6r6QywCQG4C%2BrAH91%2BpKZA0OuqP3y0fKlDasGIuonT9ZaaNcrq0Vn7HDuOWz0ykFg%3D&Expires=1673522798",
      "aff_network": [
        "Unknown"
      ],
      "category": "Unknown"
    },
    "16": {
      "creative_id": 3516515812,
      "creative_title": "LÖSEV'den sececeginiz hediyeler, YENI BIR HAYATA BASLANGIÇ OLACAKTIR.",
      "translate_creative_title": "The gifts you will choose from LÖSEV will be a new life.",
      "lp_domain": "lsvdukkan.com",
      "ad_network": [
        "EngageYa"
      ],
      "creative_first_seen": "2022-12-06T16:16:03Z",
      "creative_last_seen": "2022-12-08T01:50:22Z",
      "gravity": 1,
      "ad_strength": 6,
      "geo": [
        "TR"
      ],
      "devices": [
        "Desktop"
      ],
      "language": [
        "TR"
      ],
      "technology": [],
      "creative_image_name": "https://s3.amazonaws.com/resources.anstrex.com/thumbnails/engageya_com_haber7_com_2022_12_06_c60549a7.jpg?AWSAccessKeyId=ASIAYFCKTKJLBNYOXL7T&Signature=zEG7LJcZAAEChvidJiXf3nOnEzs%3D&x-amz-security-token=IQoJb3JpZ2luX2VjEBsaCXVzLWVhc3QtMSJHMEUCIQDIgBtf2mvRpUHZexQ%2BZ0H2gnyxMX%2F7gRvueAQGurqk7wIgM%2FpjZw7U1ueiB2C8jM%2BL5MIeooJvtclMv5LlZD30fLoq%2BAIIdBAAGgw1NjA2NDk2ODc2MzgiDD%2BS0k301DQC8pY2%2FyrVArnBzV1t7kbMteTLrA0ZtKSl1Oo2BbSTozZrBp02A31tqUj8%2FEDG2IRc%2BMQZq%2FABOfKo3gd35efXxFs9HoyuHqYjW7S02OYptDc1XRyL7FZgGNjo4Gd2KHeo%2F6FOiEkq3onCX9B4c8P%2F5UFtkDIddFSFiWLcGXR8OejgIJfUsuWfem%2BZY1XGLQ1NmcaGIwU1Z825EVRW7mBXAtjdcRAw8uv26teDADoaJIESsePsF7hCEXHlcWRWIO8%2F7jFUU2bHdpEa8B1y0ccO8Qz27304S7Yxablpr7FzJb8TjBFGW35xDJrTw%2FIiJ64rYBY%2Bsk2GiJ%2FCFDlSwRVWviIH9XmLh5%2BiAJXQ%2BRmVlr7RyOUKB0HwqXVOudqbRyx1s4s23YRVYCqgdHcJA5shORJyL%2F8RGNJgnKnzgjZV9hb%2FGu4%2BmffXfllVGw6ZkSwu9WRLiiewLbqdS0w%2FMNzX750GOp4Bzol9rohrSFxVCDJWEcQh3EbmmMN0xw%2FN3moiYhXivtwnu%2BuD9CaIv95eOOlFnWrrTP8RYdFVRvYJPaz0kUZkT%2BfUhleK1W5WY6VhBRv%2BdKBxmBslr%2F8Lgr8fje95TgbBhBDwT9B6y6s8GQnilQ6r6QywCQG4C%2BrAH91%2BpKZA0OuqP3y0fKlDasGIuonT9ZaaNcrq0Vn7HDuOWz0ykFg%3D&Expires=1673522798",
      "category": "Motorsports"
    },
    "17": {
      "creative_id": 3515713325,
      "creative_title": "Find The Best Stocks",
      "translate_creative_title": "",
      "lp_domain": "digital-assets.trade",
      "ad_network": [
        "Adblade"
      ],
      "creative_first_seen": "2022-12-03T05:59:51Z",
      "creative_last_seen": "2022-12-04T07:12:41Z",
      "gravity": 1,
      "ad_strength": 6,
      "geo": [
        "CA"
      ],
      "devices": [
        "Desktop"
      ],
      "language": [
        "EN"
      ],
      "technology": [],
      "creative_image_name": "https://s3.amazonaws.com/resources.anstrex.com/thumbnails/adblade_com_fastweather_com_2022_12_03_8e4d1af5.jpg?AWSAccessKeyId=ASIAYFCKTKJLBNYOXL7T&Signature=KEnIF6pLP4DsVMFMPmAeMSBqKNw%3D&x-amz-security-token=IQoJb3JpZ2luX2VjEBsaCXVzLWVhc3QtMSJHMEUCIQDIgBtf2mvRpUHZexQ%2BZ0H2gnyxMX%2F7gRvueAQGurqk7wIgM%2FpjZw7U1ueiB2C8jM%2BL5MIeooJvtclMv5LlZD30fLoq%2BAIIdBAAGgw1NjA2NDk2ODc2MzgiDD%2BS0k301DQC8pY2%2FyrVArnBzV1t7kbMteTLrA0ZtKSl1Oo2BbSTozZrBp02A31tqUj8%2FEDG2IRc%2BMQZq%2FABOfKo3gd35efXxFs9HoyuHqYjW7S02OYptDc1XRyL7FZgGNjo4Gd2KHeo%2F6FOiEkq3onCX9B4c8P%2F5UFtkDIddFSFiWLcGXR8OejgIJfUsuWfem%2BZY1XGLQ1NmcaGIwU1Z825EVRW7mBXAtjdcRAw8uv26teDADoaJIESsePsF7hCEXHlcWRWIO8%2F7jFUU2bHdpEa8B1y0ccO8Qz27304S7Yxablpr7FzJb8TjBFGW35xDJrTw%2FIiJ64rYBY%2Bsk2GiJ%2FCFDlSwRVWviIH9XmLh5%2BiAJXQ%2BRmVlr7RyOUKB0HwqXVOudqbRyx1s4s23YRVYCqgdHcJA5shORJyL%2F8RGNJgnKnzgjZV9hb%2FGu4%2BmffXfllVGw6ZkSwu9WRLiiewLbqdS0w%2FMNzX750GOp4Bzol9rohrSFxVCDJWEcQh3EbmmMN0xw%2FN3moiYhXivtwnu%2BuD9CaIv95eOOlFnWrrTP8RYdFVRvYJPaz0kUZkT%2BfUhleK1W5WY6VhBRv%2BdKBxmBslr%2F8Lgr8fje95TgbBhBDwT9B6y6s8GQnilQ6r6QywCQG4C%2BrAH91%2BpKZA0OuqP3y0fKlDasGIuonT9ZaaNcrq0Vn7HDuOWz0ykFg%3D&Expires=1673522798",
      "category": "Unknown"
    },
    "18": {
      "creative_id": 3515713149,
      "creative_title": "Multiply your investments in just 4 weeks",
      "translate_creative_title": "",
      "lp_domain": "digital-assets.trade",
      "ad_network": [
        "Adblade"
      ],
      "creative_first_seen": "2022-12-03T05:58:36Z",
      "creative_last_seen": "2022-12-04T07:12:41Z",
      "gravity": 1,
      "ad_strength": 6,
      "geo": [
        "CA"
      ],
      "devices": [
        "Desktop"
      ],
      "language": [
        "EN"
      ],
      "technology": [],
      "creative_image_name": "https://s3.amazonaws.com/resources.anstrex.com/thumbnails/adblade_com_fastweather_com_2022_12_03_b460d597.jpg?AWSAccessKeyId=ASIAYFCKTKJLBNYOXL7T&Signature=yyUhyJn%2FuSLpq1svwe43iYQELYE%3D&x-amz-security-token=IQoJb3JpZ2luX2VjEBsaCXVzLWVhc3QtMSJHMEUCIQDIgBtf2mvRpUHZexQ%2BZ0H2gnyxMX%2F7gRvueAQGurqk7wIgM%2FpjZw7U1ueiB2C8jM%2BL5MIeooJvtclMv5LlZD30fLoq%2BAIIdBAAGgw1NjA2NDk2ODc2MzgiDD%2BS0k301DQC8pY2%2FyrVArnBzV1t7kbMteTLrA0ZtKSl1Oo2BbSTozZrBp02A31tqUj8%2FEDG2IRc%2BMQZq%2FABOfKo3gd35efXxFs9HoyuHqYjW7S02OYptDc1XRyL7FZgGNjo4Gd2KHeo%2F6FOiEkq3onCX9B4c8P%2F5UFtkDIddFSFiWLcGXR8OejgIJfUsuWfem%2BZY1XGLQ1NmcaGIwU1Z825EVRW7mBXAtjdcRAw8uv26teDADoaJIESsePsF7hCEXHlcWRWIO8%2F7jFUU2bHdpEa8B1y0ccO8Qz27304S7Yxablpr7FzJb8TjBFGW35xDJrTw%2FIiJ64rYBY%2Bsk2GiJ%2FCFDlSwRVWviIH9XmLh5%2BiAJXQ%2BRmVlr7RyOUKB0HwqXVOudqbRyx1s4s23YRVYCqgdHcJA5shORJyL%2F8RGNJgnKnzgjZV9hb%2FGu4%2BmffXfllVGw6ZkSwu9WRLiiewLbqdS0w%2FMNzX750GOp4Bzol9rohrSFxVCDJWEcQh3EbmmMN0xw%2FN3moiYhXivtwnu%2BuD9CaIv95eOOlFnWrrTP8RYdFVRvYJPaz0kUZkT%2BfUhleK1W5WY6VhBRv%2BdKBxmBslr%2F8Lgr8fje95TgbBhBDwT9B6y6s8GQnilQ6r6QywCQG4C%2BrAH91%2BpKZA0OuqP3y0fKlDasGIuonT9ZaaNcrq0Vn7HDuOWz0ykFg%3D&Expires=1673522798",
      "category": "Unknown"
    },
    "19": {
      "creative_id": 3515712974,
      "creative_title": "Trading is easy",
      "translate_creative_title": "",
      "lp_domain": "digital-assets.trade",
      "ad_network": [
        "Adblade"
      ],
      "creative_first_seen": "2022-12-03T05:57:21Z",
      "creative_last_seen": "2022-12-04T07:12:41Z",
      "gravity": 1,
      "ad_strength": 6,
      "geo": [
        "CA"
      ],
      "devices": [
        "Desktop"
      ],
      "language": [
        "EN"
      ],
      "technology": [],
      "creative_image_name": "https://s3.amazonaws.com/resources.anstrex.com/thumbnails/adblade_com_fastweather_com_2022_12_03_9e24a008.jpg?AWSAccessKeyId=ASIAYFCKTKJLBNYOXL7T&Signature=a25%2BlqnMc49ak86bP%2FBKY41LbDU%3D&x-amz-security-token=IQoJb3JpZ2luX2VjEBsaCXVzLWVhc3QtMSJHMEUCIQDIgBtf2mvRpUHZexQ%2BZ0H2gnyxMX%2F7gRvueAQGurqk7wIgM%2FpjZw7U1ueiB2C8jM%2BL5MIeooJvtclMv5LlZD30fLoq%2BAIIdBAAGgw1NjA2NDk2ODc2MzgiDD%2BS0k301DQC8pY2%2FyrVArnBzV1t7kbMteTLrA0ZtKSl1Oo2BbSTozZrBp02A31tqUj8%2FEDG2IRc%2BMQZq%2FABOfKo3gd35efXxFs9HoyuHqYjW7S02OYptDc1XRyL7FZgGNjo4Gd2KHeo%2F6FOiEkq3onCX9B4c8P%2F5UFtkDIddFSFiWLcGXR8OejgIJfUsuWfem%2BZY1XGLQ1NmcaGIwU1Z825EVRW7mBXAtjdcRAw8uv26teDADoaJIESsePsF7hCEXHlcWRWIO8%2F7jFUU2bHdpEa8B1y0ccO8Qz27304S7Yxablpr7FzJb8TjBFGW35xDJrTw%2FIiJ64rYBY%2Bsk2GiJ%2FCFDlSwRVWviIH9XmLh5%2BiAJXQ%2BRmVlr7RyOUKB0HwqXVOudqbRyx1s4s23YRVYCqgdHcJA5shORJyL%2F8RGNJgnKnzgjZV9hb%2FGu4%2BmffXfllVGw6ZkSwu9WRLiiewLbqdS0w%2FMNzX750GOp4Bzol9rohrSFxVCDJWEcQh3EbmmMN0xw%2FN3moiYhXivtwnu%2BuD9CaIv95eOOlFnWrrTP8RYdFVRvYJPaz0kUZkT%2BfUhleK1W5WY6VhBRv%2BdKBxmBslr%2F8Lgr8fje95TgbBhBDwT9B6y6s8GQnilQ6r6QywCQG4C%2BrAH91%2BpKZA0OuqP3y0fKlDasGIuonT9ZaaNcrq0Vn7HDuOWz0ykFg%3D&Expires=1673522798",
      "category": "Unknown"
    },
    "20": {
      "creative_id": 3515712821,
      "creative_title": "Real traders have real strategies",
      "translate_creative_title": "",
      "lp_domain": "digital-assets.trade",
      "ad_network": [
        "Adblade"
      ],
      "creative_first_seen": "2022-12-03T05:56:07Z",
      "creative_last_seen": "2022-12-04T07:12:41Z",
      "gravity": 1,
      "ad_strength": 6,
      "geo": [
        "CA"
      ],
      "devices": [
        "Desktop"
      ],
      "language": [
        "EN"
      ],
      "technology": [],
      "creative_image_name": "https://s3.amazonaws.com/resources.anstrex.com/thumbnails/adblade_com_fastweather_com_2022_12_03_2d725e5e.jpg?AWSAccessKeyId=ASIAYFCKTKJLBNYOXL7T&Signature=L5JNgKaJl7JkPAzVrJNwOuOl5xM%3D&x-amz-security-token=IQoJb3JpZ2luX2VjEBsaCXVzLWVhc3QtMSJHMEUCIQDIgBtf2mvRpUHZexQ%2BZ0H2gnyxMX%2F7gRvueAQGurqk7wIgM%2FpjZw7U1ueiB2C8jM%2BL5MIeooJvtclMv5LlZD30fLoq%2BAIIdBAAGgw1NjA2NDk2ODc2MzgiDD%2BS0k301DQC8pY2%2FyrVArnBzV1t7kbMteTLrA0ZtKSl1Oo2BbSTozZrBp02A31tqUj8%2FEDG2IRc%2BMQZq%2FABOfKo3gd35efXxFs9HoyuHqYjW7S02OYptDc1XRyL7FZgGNjo4Gd2KHeo%2F6FOiEkq3onCX9B4c8P%2F5UFtkDIddFSFiWLcGXR8OejgIJfUsuWfem%2BZY1XGLQ1NmcaGIwU1Z825EVRW7mBXAtjdcRAw8uv26teDADoaJIESsePsF7hCEXHlcWRWIO8%2F7jFUU2bHdpEa8B1y0ccO8Qz27304S7Yxablpr7FzJb8TjBFGW35xDJrTw%2FIiJ64rYBY%2Bsk2GiJ%2FCFDlSwRVWviIH9XmLh5%2BiAJXQ%2BRmVlr7RyOUKB0HwqXVOudqbRyx1s4s23YRVYCqgdHcJA5shORJyL%2F8RGNJgnKnzgjZV9hb%2FGu4%2BmffXfllVGw6ZkSwu9WRLiiewLbqdS0w%2FMNzX750GOp4Bzol9rohrSFxVCDJWEcQh3EbmmMN0xw%2FN3moiYhXivtwnu%2BuD9CaIv95eOOlFnWrrTP8RYdFVRvYJPaz0kUZkT%2BfUhleK1W5WY6VhBRv%2BdKBxmBslr%2F8Lgr8fje95TgbBhBDwT9B6y6s8GQnilQ6r6QywCQG4C%2BrAH91%2BpKZA0OuqP3y0fKlDasGIuonT9ZaaNcrq0Vn7HDuOWz0ykFg%3D&Expires=1673522798",
      "category": "Unknown"
    },
    "21": {
      "creative_id": 3515456227,
      "creative_title": "Άνεση & ξεκούραση με ακουστικά βαρηκοΐας τελε&upsilo",
      "translate_creative_title": "Comfort & Rest with Hearing aids Ceremony & Upsilo <PPPP>\n",
      "lp_domain": "acoustic-care.gr",
      "ad_network": [
        "EngageYa"
      ],
      "creative_first_seen": "2022-12-01T12:20:30Z",
      "creative_last_seen": "2022-12-03T10:23:57Z",
      "gravity": 1,
      "ad_strength": 6,
      "geo": [
        "GR"
      ],
      "devices": [
        "Mobile"
      ],
      "language": [
        "EL"
      ],
      "technology": [
        "AdsenseArbitrage"
      ],
      "creative_image_name": "https://s3.amazonaws.com/resources.anstrex.com/thumbnails/engageya_com_parapolitika_gr_2022_12_01_693ca940.jpg?AWSAccessKeyId=ASIAYFCKTKJLBNYOXL7T&Signature=adM9rd4pgNu13tPR6Gb%2FD7ud6Lk%3D&x-amz-security-token=IQoJb3JpZ2luX2VjEBsaCXVzLWVhc3QtMSJHMEUCIQDIgBtf2mvRpUHZexQ%2BZ0H2gnyxMX%2F7gRvueAQGurqk7wIgM%2FpjZw7U1ueiB2C8jM%2BL5MIeooJvtclMv5LlZD30fLoq%2BAIIdBAAGgw1NjA2NDk2ODc2MzgiDD%2BS0k301DQC8pY2%2FyrVArnBzV1t7kbMteTLrA0ZtKSl1Oo2BbSTozZrBp02A31tqUj8%2FEDG2IRc%2BMQZq%2FABOfKo3gd35efXxFs9HoyuHqYjW7S02OYptDc1XRyL7FZgGNjo4Gd2KHeo%2F6FOiEkq3onCX9B4c8P%2F5UFtkDIddFSFiWLcGXR8OejgIJfUsuWfem%2BZY1XGLQ1NmcaGIwU1Z825EVRW7mBXAtjdcRAw8uv26teDADoaJIESsePsF7hCEXHlcWRWIO8%2F7jFUU2bHdpEa8B1y0ccO8Qz27304S7Yxablpr7FzJb8TjBFGW35xDJrTw%2FIiJ64rYBY%2Bsk2GiJ%2FCFDlSwRVWviIH9XmLh5%2BiAJXQ%2BRmVlr7RyOUKB0HwqXVOudqbRyx1s4s23YRVYCqgdHcJA5shORJyL%2F8RGNJgnKnzgjZV9hb%2FGu4%2BmffXfllVGw6ZkSwu9WRLiiewLbqdS0w%2FMNzX750GOp4Bzol9rohrSFxVCDJWEcQh3EbmmMN0xw%2FN3moiYhXivtwnu%2BuD9CaIv95eOOlFnWrrTP8RYdFVRvYJPaz0kUZkT%2BfUhleK1W5WY6VhBRv%2BdKBxmBslr%2F8Lgr8fje95TgbBhBDwT9B6y6s8GQnilQ6r6QywCQG4C%2BrAH91%2BpKZA0OuqP3y0fKlDasGIuonT9ZaaNcrq0Vn7HDuOWz0ykFg%3D&Expires=1673522798",
      "category": "Boating"
    },
    "22": {
      "creative_id": 3515241238,
      "creative_title": "Ela tinha comido esta fruta estranha regularmente e ela perdeu 10 kg em 10 dias",
      "translate_creative_title": "She had eaten this strange fruit regularly and she lost 10 kg in 10 days <PPPP>\n",
      "lp_domain": "slim-me.eu",
      "ad_network": [
        "EngageYa"
      ],
      "creative_first_seen": "2022-11-30T13:01:11Z",
      "creative_last_seen": "2022-12-02T04:15:58Z",
      "gravity": 1,
      "ad_strength": 6,
      "geo": [
        "PT"
      ],
      "devices": [
        "Mobile"
      ],
      "language": [
        "PT"
      ],
      "technology": [],
      "creative_image_name": "https://s3.amazonaws.com/resources.anstrex.com/thumbnails/engageya_com_record_pt_2022_11_30_68af5e93.jpg?AWSAccessKeyId=ASIAYFCKTKJLBNYOXL7T&Signature=scSsld2Twe4L%2Bef3YCuLybOI39o%3D&x-amz-security-token=IQoJb3JpZ2luX2VjEBsaCXVzLWVhc3QtMSJHMEUCIQDIgBtf2mvRpUHZexQ%2BZ0H2gnyxMX%2F7gRvueAQGurqk7wIgM%2FpjZw7U1ueiB2C8jM%2BL5MIeooJvtclMv5LlZD30fLoq%2BAIIdBAAGgw1NjA2NDk2ODc2MzgiDD%2BS0k301DQC8pY2%2FyrVArnBzV1t7kbMteTLrA0ZtKSl1Oo2BbSTozZrBp02A31tqUj8%2FEDG2IRc%2BMQZq%2FABOfKo3gd35efXxFs9HoyuHqYjW7S02OYptDc1XRyL7FZgGNjo4Gd2KHeo%2F6FOiEkq3onCX9B4c8P%2F5UFtkDIddFSFiWLcGXR8OejgIJfUsuWfem%2BZY1XGLQ1NmcaGIwU1Z825EVRW7mBXAtjdcRAw8uv26teDADoaJIESsePsF7hCEXHlcWRWIO8%2F7jFUU2bHdpEa8B1y0ccO8Qz27304S7Yxablpr7FzJb8TjBFGW35xDJrTw%2FIiJ64rYBY%2Bsk2GiJ%2FCFDlSwRVWviIH9XmLh5%2BiAJXQ%2BRmVlr7RyOUKB0HwqXVOudqbRyx1s4s23YRVYCqgdHcJA5shORJyL%2F8RGNJgnKnzgjZV9hb%2FGu4%2BmffXfllVGw6ZkSwu9WRLiiewLbqdS0w%2FMNzX750GOp4Bzol9rohrSFxVCDJWEcQh3EbmmMN0xw%2FN3moiYhXivtwnu%2BuD9CaIv95eOOlFnWrrTP8RYdFVRvYJPaz0kUZkT%2BfUhleK1W5WY6VhBRv%2BdKBxmBslr%2F8Lgr8fje95TgbBhBDwT9B6y6s8GQnilQ6r6QywCQG4C%2BrAH91%2BpKZA0OuqP3y0fKlDasGIuonT9ZaaNcrq0Vn7HDuOWz0ykFg%3D&Expires=1673522798",
      "category": "Environment"
    },
    "23": {
      "creative_id": 3514935352,
      "creative_title": "ΣΟΚ! Δες Ποιό Προϊόν Δίνει Άμεση Λύση Στην Τριχόπτωση!",
      "translate_creative_title": "SHOCK! See which product gives immediate solution to hair loss! <PPPP>\n",
      "lp_domain": "getkeragaine.com",
      "ad_network": [
        "EngageYa"
      ],
      "creative_first_seen": "2022-11-29T23:09:04Z",
      "creative_last_seen": "2022-12-01T19:40:57Z",
      "gravity": 1,
      "ad_strength": 6,
      "geo": [
        "GR"
      ],
      "devices": [
        "Mobile"
      ],
      "language": [
        "EL"
      ],
      "technology": [
        "WordPress"
      ],
      "creative_image_name": "https://s3.amazonaws.com/resources.anstrex.com/thumbnails/engageya_com_economico_gr_2022_11_29_18d3593b.jpg?AWSAccessKeyId=ASIAYFCKTKJLBNYOXL7T&Signature=nKCjJhFzE3Ee%2F3qNx9ZWrBhEkBE%3D&x-amz-security-token=IQoJb3JpZ2luX2VjEBsaCXVzLWVhc3QtMSJHMEUCIQDIgBtf2mvRpUHZexQ%2BZ0H2gnyxMX%2F7gRvueAQGurqk7wIgM%2FpjZw7U1ueiB2C8jM%2BL5MIeooJvtclMv5LlZD30fLoq%2BAIIdBAAGgw1NjA2NDk2ODc2MzgiDD%2BS0k301DQC8pY2%2FyrVArnBzV1t7kbMteTLrA0ZtKSl1Oo2BbSTozZrBp02A31tqUj8%2FEDG2IRc%2BMQZq%2FABOfKo3gd35efXxFs9HoyuHqYjW7S02OYptDc1XRyL7FZgGNjo4Gd2KHeo%2F6FOiEkq3onCX9B4c8P%2F5UFtkDIddFSFiWLcGXR8OejgIJfUsuWfem%2BZY1XGLQ1NmcaGIwU1Z825EVRW7mBXAtjdcRAw8uv26teDADoaJIESsePsF7hCEXHlcWRWIO8%2F7jFUU2bHdpEa8B1y0ccO8Qz27304S7Yxablpr7FzJb8TjBFGW35xDJrTw%2FIiJ64rYBY%2Bsk2GiJ%2FCFDlSwRVWviIH9XmLh5%2BiAJXQ%2BRmVlr7RyOUKB0HwqXVOudqbRyx1s4s23YRVYCqgdHcJA5shORJyL%2F8RGNJgnKnzgjZV9hb%2FGu4%2BmffXfllVGw6ZkSwu9WRLiiewLbqdS0w%2FMNzX750GOp4Bzol9rohrSFxVCDJWEcQh3EbmmMN0xw%2FN3moiYhXivtwnu%2BuD9CaIv95eOOlFnWrrTP8RYdFVRvYJPaz0kUZkT%2BfUhleK1W5WY6VhBRv%2BdKBxmBslr%2F8Lgr8fje95TgbBhBDwT9B6y6s8GQnilQ6r6QywCQG4C%2BrAH91%2BpKZA0OuqP3y0fKlDasGIuonT9ZaaNcrq0Vn7HDuOWz0ykFg%3D&Expires=1673522798",
      "aff_tracker": [
        "FunnelFlux"
      ],
      "category": "Boating"
    },
    "24": {
      "creative_id": 3514613762,
      "creative_title": "Wahnsinn: Gewicht Zu Verlieren,körper Innerhalb Eines Monats Von Xxl Bis M",
      "translate_creative_title": "Madness: Losing weight, body from XXL to M <PPPP> Höh1e of the lions within a month\n",
      "lp_domain": "freundin.de",
      "ad_network": [
        "Revcontent"
      ],
      "creative_first_seen": "2022-11-29T07:57:21Z",
      "creative_last_seen": "2022-11-30T09:32:41Z",
      "gravity": 1,
      "ad_strength": 6,
      "geo": [
        "DE"
      ],
      "devices": [
        "Desktop",
        "Mobile"
      ],
      "language": [
        "DE"
      ],
      "technology": [],
      "creative_image_name": "https://s3.amazonaws.com/resources.anstrex.com/thumbnails/revcontent_wkbn_com_2022_11_29_ac8a5908.jpg?AWSAccessKeyId=ASIAYFCKTKJLBNYOXL7T&Signature=9JqlQl1x%2F4U%2BeBcfNMRZBkX1deU%3D&x-amz-security-token=IQoJb3JpZ2luX2VjEBsaCXVzLWVhc3QtMSJHMEUCIQDIgBtf2mvRpUHZexQ%2BZ0H2gnyxMX%2F7gRvueAQGurqk7wIgM%2FpjZw7U1ueiB2C8jM%2BL5MIeooJvtclMv5LlZD30fLoq%2BAIIdBAAGgw1NjA2NDk2ODc2MzgiDD%2BS0k301DQC8pY2%2FyrVArnBzV1t7kbMteTLrA0ZtKSl1Oo2BbSTozZrBp02A31tqUj8%2FEDG2IRc%2BMQZq%2FABOfKo3gd35efXxFs9HoyuHqYjW7S02OYptDc1XRyL7FZgGNjo4Gd2KHeo%2F6FOiEkq3onCX9B4c8P%2F5UFtkDIddFSFiWLcGXR8OejgIJfUsuWfem%2BZY1XGLQ1NmcaGIwU1Z825EVRW7mBXAtjdcRAw8uv26teDADoaJIESsePsF7hCEXHlcWRWIO8%2F7jFUU2bHdpEa8B1y0ccO8Qz27304S7Yxablpr7FzJb8TjBFGW35xDJrTw%2FIiJ64rYBY%2Bsk2GiJ%2FCFDlSwRVWviIH9XmLh5%2BiAJXQ%2BRmVlr7RyOUKB0HwqXVOudqbRyx1s4s23YRVYCqgdHcJA5shORJyL%2F8RGNJgnKnzgjZV9hb%2FGu4%2BmffXfllVGw6ZkSwu9WRLiiewLbqdS0w%2FMNzX750GOp4Bzol9rohrSFxVCDJWEcQh3EbmmMN0xw%2FN3moiYhXivtwnu%2BuD9CaIv95eOOlFnWrrTP8RYdFVRvYJPaz0kUZkT%2BfUhleK1W5WY6VhBRv%2BdKBxmBslr%2F8Lgr8fje95TgbBhBDwT9B6y6s8GQnilQ6r6QywCQG4C%2BrAH91%2BpKZA0OuqP3y0fKlDasGIuonT9ZaaNcrq0Vn7HDuOWz0ykFg%3D&Expires=1673522798",
      "category": "Music"
    }
  }
}
Headers:
Name	Description	Type
Date		string
Example: Mon, 09 Jan 2023 10:26:38 GMT
Content-Type		string
Example: application/json
Content-Length		integer
Example: 40659
Connection		string
Example: keep-alive
x-amzn-RequestId		string
Example: 77ff959d-f3e7-4fc8-9819-a0d31fdb37d9
x-amz-apigw-id		string
Example: eeHKVHHrIAMFoig=
X-Amzn-Trace-Id		string
Example: Root=1-63bbebdb-0551abdb62d7fadc4199a484;Sampled=0