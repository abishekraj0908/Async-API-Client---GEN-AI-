import logging
def log_setup(name):
    #creating a logger object
    logger = logging.getLogger(name)
    
    #Setting the severity level of the logger to INFO
    if not logger.handlers:
        logger.setLevel(logging.INFO)
        
        # Creating a StreamHandler and a FileHandler to output logs to both the console and a file
        console = logging.StreamHandler()
        file = logging.FileHandler("app.log")
        
        # Creating a formatter to specify the output format
        formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
        
        #Handing over the formatter to both the handlers
        console.setFormatter(formatter)
        file.setFormatter(formatter)
        
        #Adding the handlers to the logger object
        logger.addHandler(console)
        logger.addHandler(file)
        
    return logger

    
    
