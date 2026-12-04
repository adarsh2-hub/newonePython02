import logging
logging=logging.basicConfig(filename="app.log",level=logging.DEBUG,format="%(levelname)s:%(message)s")
logging.debug("Application started..")
logging.info("User logged in..")
logging.error("Something went wrong..")