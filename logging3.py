import logging
logging.basicConfig(filename="student.log",level=logging.INFO,format="%(levelname)s:%(message)s")
logging.info("Student regestered successfully..")
logging.warning("Student marks are pending..")
logging.error("Student data not found..")