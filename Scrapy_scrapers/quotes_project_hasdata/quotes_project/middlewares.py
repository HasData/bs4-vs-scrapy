import json
from scrapy.http import Request

class HasDataMiddleware:
    def process_request(self, request, spider):
        # Allow requests to API HasData
        if request.meta.get('hasdata_api_request'):
            return None
        
        # 1. Retrieve the API key from settings
        api_key = spider.settings.get('HASDATA_API_KEY')
        
        # 2. Construct the payload
        payload = {
            "url": request.url,
            "outputFormat": ["html"],
            # "jsRendering": True,  # <--- Uncomment for React/Vue sites
            # "proxyCountry": "US" # <--- Uncomment for geo-restricted data
        }
        
        new_meta = request.meta.copy()
        new_meta.update({
            'original_url': request.url,
            'hasdata_api_request': True,
            'dont_merge_cookies': True
        })

        # 3. Create a NEW request to the HasData API
        new_request = Request(
            url="https://api.hasdata.com/scrape/web",
            method="POST",
            headers={
                'Content-Type': 'application/json',
                'x-api-key': api_key
            },
            body=json.dumps(payload).encode('utf-8'), 
            meta=new_meta,
            callback=request.callback,  # Save callback
            errback=request.errback,    # Save errback
            dont_filter=True
        )
        
        # 4. Return the new request instead of modifying the original
        return new_request
    
    def process_response(self, request, response, spider):
        # 5. Restore the original URL
        original_url = request.meta.get('original_url')
        
        if original_url:
            return response.replace(url=original_url)
        
        return response