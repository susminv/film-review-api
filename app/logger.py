import logging

# Configure logging
logger = logging.getLogger("film_rental_api")

logger.setLevel(logging.INFO)

# Create handlers
streamHandler = logging.StreamHandler()
fileHandler = logging.FileHandler("app.log")
formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(name)s : %(message)s')

# Add formatter to handlers
streamHandler.setFormatter(formatter)
fileHandler.setFormatter(formatter)

# Add handlers to logger
logger.addHandler(streamHandler)
logger.addHandler(fileHandler)
