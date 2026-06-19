from spark.utils.spark_session import get_spark

from spark.logging.logger import get_logger


logger = get_logger()

logger.info(
    "Starting RetailLake Platform Health Check"
)

spark = get_spark()

logger.info(
    f"Spark Version: {spark.version}"
)

logger.info(
    "RetailLake Platform Ready"
)

spark.stop()