from models.Emp_Model import LeaveRequest

leave_requests = []


# Create Leave
def create_leave(leave):
    leave_requests.append(leave)
    return leave


# Get All Leaves
def get_all_leaves(leave_type=None):
    if leave_type:
        return [
            leave for leave in leave_requests
            if leave.leave_type.lower() == leave_type.lower()
        ]

    return leave_requests


# Get Leave By ID
def get_leave_by_id(request_id):
    for leave in leave_requests:
        if leave.request_id == request_id:
            return leave

    return None


# Update Leave Status
def update_leave_status(request_id, status):
    for leave in leave_requests:
        if leave.request_id == request_id:
            leave.status = status
            return leave

    return None
