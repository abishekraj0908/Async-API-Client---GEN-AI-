import asyncio
import aiohttp
import random
from Logger_System import log_setup
from Configuration import Async_Config
import Exception_Handler

# Initializing the logger object using the log_setup function from Logger_System.py
logger = log_setup(__name__)

# Creating the asyncAPIClass which will handle the asynchronous API calls and manage the session
class AsyncAPIClass:
    def __init__(self,config: Async_Config):
        self.config = config
        self.session = None
        self.base_delay = 1
        self.semaphore = asyncio.Semaphore(self.config.ConcurrencyLimit)
    
    # Implementing __aenter__ and __aexit__ methods to manage the lifecycle of the aiohttp session    
    async def __aenter__(self):
        self.session = aiohttp.ClientSession()
        logger.info("Program Started")
        logger.info("Here are the list of Pokemon names that have been fetched from the URLs")
        return self
    
    async def __aexit__(self, exc_type, exc, tb):
        await self.session.close()
        
    # Implementing the fetch method to make asynchronous API calls with retry logic and error handling for one URL at a time
    async def fetch(self, url):
        async with self.semaphore:
            for attempt in range(self.config.RetryAttempts):
                try:
                    async with self.session.get(url, timeout = self.config.Timeout) as response:
                        response.raise_for_status()
                        data = await response.json()
                    message = data["name"]
                    return message
                
                # Non retryable error handling for invalid URLs    
                except aiohttp.InvalidURL as e:
                    logger.exception(f"Invalid URL has been provided: {url}")
                    raise Exception_Handler.InvalidUrl(f"Invalid URL: {url}") from e
                
                # Non retryable error handling for client errors (4xx) and server errors (5xx) that are not related to timeouts or rate limits
                except aiohttp.ClientResponseError as e:
                    if 400 <= e.status < 500:
                        logger.exception(f"Server returned an error response for {url}: {e.status}")
                        raise Exception_Handler.ResponseError(f"Server error response for {url}: {e.status}") from e
                    
                # Retryable error handling for timeouts and server errors with exponential backoff
                except (asyncio.TimeoutError, aiohttp.ClientResponseError) as e:
                    if attempt == self.config.RetryAttempts - 1:
                        logger.exception(f"All the retry attempts have been exhausted for {url}")
                        raise Exception_Handler.MaximumRetryAttemptsReached(f"All retry attempts exhausted for {url}") from e
                    
                    else:
                        delay = self.base_delay * (2 ** attempt) + random.uniform(0, 0.5)
                        logger.warning(f"Attempt {attempt + 1} failed for {url}. retrying in {delay:.2f} seconds...")
                        await asyncio.sleep(delay)
     
     # Implementing the fetch_many method to handle multiple URLs concurrently using asyncio.gather and returning the results in a list       
    async def fetch_many(self, urls):
        tasks = [self.fetch(url) for url in urls]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        return results

# Implementing the main function to create an instance of AsyncAPIClass, call the fetch_many method with a list of URLs, and print the results in a readable format    
async def main():
    config = Async_Config()
    urls = config.urls
    async with AsyncAPIClass(config) as response:
        result = await response.fetch_many(urls)
        for names in result:
            if isinstance(names, Exception_Handler.AsyncAPIError):
                logger.exception(f"An error occurred: {names}")
            else:
                logger.info(f"Pokemon Name: {names}")
        
        logger.info("Program Ended")  
if __name__ == "__main__":
    asyncio.run(main())

        
                
    
  

