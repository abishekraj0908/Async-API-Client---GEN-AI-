from dataclasses import dataclass

@dataclass(frozen = True)
class Async_Config:
    #Defining the configuration settings for AsyncAPIClass
    RetryAttempts: int = 3
    ConcurrencyLimit: int = 10
    RateLimit: int = 10
    Timeout: int = 10
   
    urls : tuple = tuple(
        f"https://pokeapi.co/api/v2/pokemon/{i}" for i in range(1, 101)
    )
    