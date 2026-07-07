from datetime import datetime
import uuid

from config import (
    OPERATOR_ID,
    OPERATOR_NAME,
    MACHINE_ID
)


SESSION_ID = str(uuid.uuid4())

SESSION_START_TIME = datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def get_session_context():
    """
    Return current operator/session context.
    """

    return {
        "session_id": SESSION_ID,
        "operator_id": OPERATOR_ID,
        "operator_name": OPERATOR_NAME,
        "machine_id": MACHINE_ID,
        "session_start_time": SESSION_START_TIME
    }