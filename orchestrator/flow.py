from agents.classifier import classify_input
from agents.router import route_task
from config.logger import logger   # ✅ ADD THIS

def process_input(data):
    logger.info("Received input")   # ✅ LOG 1

    task_type = classify_input(data)
    logger.info(f"Classified as: {task_type}")   # ✅ LOG 2

    result = route_task(task_type, data)
    logger.info("Routing completed")   # ✅ LOG 3

    return {
        "type": task_type,
        "result": result
    }